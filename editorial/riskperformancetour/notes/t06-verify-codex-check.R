# Recompute the revised examples in riskperformancetour-v2 from the repository root.
# Rscript --vanilla editorial/riskperformancetour/notes/t06-verify-codex-check.R
# Base R only. Daily inputs are percentage points. Dollar units are stated at each step.
options(digits = 10, width = 125)
d <- read.csv("output/BAC_KO_AXUS4_daily_returns.csv", stringsAsFactors = FALSE)
est <- read.csv("output/BAC_KO_AXUS4_estimates.csv", stringsAsFactors = FALSE)
rnd <- function(x, k = 0) sign(x) * floor(abs(x) * 10^k + .5 + 1e-9) / 10^k
check <- function(name, x, target, k = NULL) {
    if (!is.null(k)) x <- rnd(x, k)
    if (length(x) != length(target) || any(!is.finite(x)) ||
        max(abs(as.numeric(x) - as.numeric(target))) > 1e-9) {
        print(list(actual = x, expected = target))
        stop(name)
    }
}
stopifnot(nrow(d) == 1259L, !is.unsorted(d$date, strictly = TRUE), nrow(est) == 12L)
r <- cbind(M = d$market_pct, BAC = d$bac_total_pct - d$usd_cash_pct,
           KO = d$ko_total_pct - d$usd_cash_pct)
rownames(r) <- d$date
check("both cash adjustments", r[,2:3], cbind(d$bac_pct, d$ko_pct))
yr <- as.integer(substr(d$date, 1, 4))
ix <- split(seq_along(yr), yr)
ix[["2018-2019"]] <- which(yr %in% 2018:2019)
ix[["eve"]] <- which(d$date > "2019-02-18" & d$date <= "2020-02-18")
check("sample lengths", lengths(ix), c(252,251,251,252,253,503,252))

# Tables 3.1 and 3.2 and the appendix. Also check the usual formulas directly.
fits <- lapply(ix, function(j) {
    m <- r[j, "M"]
    ans <- lapply(c("BAC","KO"), function(s) lm(r[j, s] ~ m))
    setNames(ans, c("BAC","KO"))
})
slopes <- function(y) sapply(fits[[as.character(y)]], function(f) unname(coef(f)[2]))
errors <- function(y) sapply(fits[[as.character(y)]], residuals)
for (i in seq_len(nrow(est))) {
    e <- est[i, ]
    j <- ix[[e$period]]
    m <- r[j,"M"]
    f <- fits[[e$period]][[e$ticker]]
    n <- length(m)
    a <- coef(f)[1]
    b <- coef(f)[2]
    S <- sum((m - mean(m))^2)
    s <- sqrt(sum(resid(f)^2) / (n-2))
    se <- s * c(sqrt(1/n + mean(m)^2/S), 1/sqrt(S))
    check("beta and intercept",c(b,a),c(cov(m,r[j,e$ticker])/var(m),mean(r[j,e$ticker])-b*mean(m)))
    check("SE", se, sqrt(diag(vcov(f))))
    check("sample dates", match(c(e$start_date,e$end_date),d$date), range(j))
    ci <- confint(f)
    check(paste(e$period, e$ticker),
          c(n, 252*c(a, ci[1,]), b, ci[2,], cor(r[j,e$ticker],m)^2, sd(m), sd(resid(f))),
          unlist(e[c("n", names(est)[6:14])]))
}
annual <- unlist(fits[as.character(2016:2020)], recursive = FALSE)
excludes <- function(f) apply(confint(f), 1, prod) > 0
byYear <- sapply(annual, excludes)
check("alpha and beta, excludes zero", rowSums(byYear), c(0,9))
stopifnot(names(which(!byYear[2,])) == "2017.KO")
hc3 <- function(f) {
    X <- model.matrix(f)
    A <- solve(crossprod(X), t(X))
    weighted <- sweep(A, 2, resid(f)/(1 - hatvalues(f)), "*")
    se <- sqrt(rowSums(weighted^2))
    ci <- coef(f) + outer(se, qt(c(.025,.975), df.residual(f)))
    ci * c(252,1)
}
cat("2018 conventional and HC3 intervals, annualized intercept in percent\n")
for (f in fits[["2018"]]) print(cbind(confint(f)*c(252,1), hc3(f)))
m <- r[ix[["2018"]],"M"]
x <- r[ix[["2018"]],"BAC"]
f <- fits[["2018"]]$BAC
check("annual intercept", 252*(mean(x)-mean(m)*coef(f)[2]), 252*coef(f)[1])
check("daily residual SD, alpha target", c(sd(resid(f)),10/252), c(1.03,.04), 2)
check("annual noise", 1.03*sqrt(252), 16, 0)
print(c(sum_returns = sum(x), annual_mean = 252*mean(x), market = 252*mean(m)*coef(f)[2],
        annual_alpha = 252*coef(f)[1], annual_SE = 252*sqrt(vcov(f)[1,1])))
two <- r[ix[["2018-2019"]],]
check("pooled SD", apply(two,2,sd), c(.95,1.51,1.01), 2)
check("correlation", cor(two)[1,2:3], c(.713,.414), 3)
for (v in list(slopes("2018-2019"), c(.713,.414)*c(1.51,1.01)/.95))
    check("pooled slopes", v, c(1.13,.44), 2)
check("explained shares", c(.713,.414)^2, c(.51,.17), 2)
check("equity beta and perpetuity", c(.6 + 1.5*(.6-.1), 1-6.6/7.5, 12/10), c(1.35,.12,1.2))
check("duration", 100*(1-(1.05/1.06)^c(1,10)), c(.94,9.04), 2)
check("real return", 100*(1.10/1.029-1), 6.9, 1)

# Insight 3.1. Standard deviations are sample standard deviations.
z <- scale(r)
mu <- colMeans(r)[2:3]
vol <- apply(r[,2:3], 2, sd)
check("means and SDs", c(mu,vol), c(.073,.035,2.197,1.258), 3)
for (loss in list(3*vol-mu, 3*rnd(vol,3)-rnd(mu,3)))
    check("three SDs below mean", loss, c(6.52,3.74), 2)
check("tail counts", colSums(z <= -3), c(12,9,14))
check("worst returns", apply(r,2,min), c(-12.50,-15.40,-9.67), 2)
check("normal count", nrow(r)*pnorm(-3), 1.7, 1)
check("Laplace probability (%)", 50*exp(-3*sqrt(2)), .72, 2)
p <- c(.05,.01,.005,.001)
k <- cbind(qnorm(1-p), -log(2*p)/sqrt(2), qt(1-p,5)*sqrt(3/5), qt(1-p,4)*sqrt(2/4))
check("shortfall multipliers", k, matrix(c(1.6,2.3,2.6,3.1, 1.6,2.8,3.3,4.4,
      1.6,2.6,3.1,4.6, 1.5,2.6,3.3,5.1),4), 1)
fifteen <- vapply(15:nrow(r), function(i) {
    j <- (i-14):i
    100*(prod(1+d$bac_total_pct[j]/100)-prod(1+d$usd_cash_pct[j]/100))
}, numeric(1))
check("three weeks",c(length(fifteen),mean(fifteen),sd(fifteen)),c(1245,1.17,8.03),2)
check("constant leverage", scale(2*r[,"BAC"]-.1), z[,"BAC"])
print(rbind(below_3SD = colSums(z <= -3), worst_z = apply(z, 2, min)))

# Episodes 1 and 3. Units of exposure are millions, volatility is in thousands.
b19 <- rnd(slopes(2019),2)
b20 <- rnd(slopes(2020),2)
marketSD <- sd(r[ix[["2019"]], "M"])
idioSD <- apply(errors(2019), 2, sd)
rho <- function(y) cor(errors(y))[1,2]
check("Table 3.6 inputs", c(b19,marketSD,idioSD), c(1.21,.41,.81,1.08,1.02), 2)
check("residual correlations", c(rho(2019), rho(2020)), c(-.177,.223), 3)
equity <- c(10,5)
B <- sum(equity*b19)+10
V <- B*8.1
a <- equity*rnd(idioSD,2)*10
e <- sqrt(sum(a^2))
check("BAC legs, hypotenuse", c(12.1*8.1,108,sqrt((12.1*8.1)^2+108^2)), c(98,108,145.8), 1)
check("BAC annualized", 145.8*sqrt(252)/1000, 2.3, 1)
check("portfolio beta", c(B, B/25), c(24.15,.966))
check("portfolio components", c(V,e,sqrt(V^2+e^2)), c(195.6,119.4,229.2), 1)
ec <- sqrt(sum(a^2)-2*.177*prod(a))
check("with correlation", c(ec, sqrt(V^2+ec^2)), c(111,224.9), 1)
actualE <- sd(drop(errors(2019) %*% equity))*10
actualV <- (sum(equity*slopes(2019))+10)*marketSD*10
check("unrounded regressions", c(actualE,sqrt(actualV^2+actualE^2)), c(111.2,224.8),1)
share <- function(x,y) 100*x^2/(x^2+y^2)
check("zero correlation split", c(share(V,e),share(e,V)), c(72.8,27.2),1)
check("split from displayed legs", c(share(195.6,111),share(111,195.6)), c(75.6,24.4),1)
print(rbind(printed = c(195.6,111,share(195.6,111)), table_inputs = c(V,ec,share(V,ec)),
            full_fit = c(actualV,actualE,share(actualV,actualE))))
te <- c((1-B/25)*.81,e/250)
te <- c(te,sqrt(sum(te^2)))
check("daily TE",te,c(.028,.478,.479),3)
check("annualized TE",te*sqrt(252),c(.437,7.584,7.597),3)
check("annualized dollars", e*sqrt(252)/1000,1.90,2)
check("TE from daily rounded components", sqrt(.028^2+.478^2),.479,3)
check("square root rule", sqrt(252),15.9,1)
check("market allocation counterexample", 1.5*sqrt(.9)+.5*sqrt(.1), sqrt(2.5))
# A short has a negative signed scale, even though its standard deviation is positive.
w <- c(rep(10,50), rep(-10,50))
# All names share variance .099. Each industry has its own .001, each stock its own .9.
side <- sign(w)
P <- .9*diag(100)+.099+.001*outer(side,side,"==")
stopifnot(min(eigen(P,symmetric=TRUE,only.values=TRUE)$values)>0)
check("long-short SD in thousands", sqrt(drop(t(w) %*% P %*% w)), sqrt(9500))
print(c(independent = sqrt(sum(w^2)), correlated = sqrt(drop(t(w) %*% P %*% w))))

# Daily attribution. PnL in dollars. Round quoted inputs before multiplying.
day <- function(x,h,b) {
    pnl <- h*x[names(h)]*1e4
    market <- h*b*x[["M"]]*1e4
    out <- cbind(pnl,market,specific=pnl-market)
    rbind(out, total=colSums(out))
}
q <- rnd(r["2018-01-02",], c(3,4,4))
check("January 2 returns", q,c(.776,1.2688,-.7595))
h <- c(KO=1,BAC=-1)
pair <- day(q, h, rnd(slopes(2017)[names(h)],2))
check("January 2 legs", pair, c(-7595,-12688,-20283, 1009,-14356,-13347, -8604,1668,-6936),0)
check("BAC short", c(1.85*.776, 1.2688-1.85*.776), c(1.44,-.17),2)
tab <- function(rounded) {
    rows <- sapply(2018:2019, function(y) {
        x <- two[substr(rownames(two),1,4)==y,]
        b <- slopes(y-1)[names(h)]
        if (rounded) b <- rnd(b,2)
        market <- sum(x[,"M"])*sum(h*b)*10
        total <- sum(x[,names(h)] %*% h)*10
        c(market, total-market,total)
    })
    rbind(t(rows),rowSums(rows))
}
check("two years, full precision, thousands", tab(FALSE),
      c(73.8,-156.9,-83.1,135,-47.6,87.4,208.8,-204.5,4.3),1)
check("two years, rounded betas", tab(TRUE)[3,], c(-82.9,87.2,4.3),1)
q <- rnd(r["2020-01-16",],3)
check("January 16 returns",q,c(.883,.139,.207))
h <- c(BAC=10,KO=5,M=10)
ep2 <- day(q, h, c(b19,M=1))
check("January 16 legs",ep2,c(13900,10350,88300,112550, 106843,18102,88300,213245,
      -92943,-7752,0,-100695),0)
check("BAC attribution in percent", c(1.21*.883,.139-1.21*.883), c(1.07,-.93),2)
print(rnd(ep2))
cat("January 16 with unrounded returns and the same displayed betas\n")
print(day(r["2020-01-16",],h,c(b19,M=1)))

# Episode 4. Holdings and dollar betas in millions.
H <- rbind(unhedged=c(M=10,BAC=10,KO=5), hedged=c(M=10-B,BAC=10,KO=5))
check("net and gross",c(rowSums(H),rowSums(abs(H))), c(25,.85,25,29.15))
check("ETF trade", -(B-10)/.98,-14.44,2)
check("eve of drawdown",slopes("eve"),c(1.3034,.4106),4)
check("2020 slopes",b20,c(1.36,.78))
D <- function(b) drop(H %*% c(1,b))
check("dollar betas",c(D(b19),D(rnd(slopes("eve"),2)),D(b20)),c(24.15,0,25.05,.9,27.5,3.35))
for (s in c("BAC","KO")) {
    j <- ix[["2020"]]
    m <- r[j,"M"]
    check("stale slope covariance",cov(r[j,s]-slopes(2019)[s]*m,m),
          (slopes(2020)[s]-slopes(2019)[s])*var(m))
}
print(cbind(rounded_eve=D(rnd(slopes("eve"),2)),full_eve=D(slopes("eve")),stress=D(b20)))

# Episode 5 and both versions of the stress tests. PnL in millions.
check("12 ordinary losses", 12*.2292, 2.75, 2)
a <- sum(equity*c(.04,.02))
check("forecast",a,.5)
shock <- c(.1,0,-.1)
check("quarter",outer(shock,D(b19))+a, c(2.915,.5,-1.915,.5,.5,.5))
check("stress debit", D(b20)[2]*.1,.335)
check("quarter risk",.1194*sqrt(63),.95,2)
days <- c("2020-03-09","2020-03-16")
j <- which(d$date >= "2020-02-19" & d$date <= "2020-03-23")
stopifnot(length(j)==24, d$date[j[1]-1]=="2020-02-18")
cash <- d$usd_cash_pct[j]/100
ret <- r[j,]/100
growth <- apply(1+ret+cash, 2,cumprod)
fund <- cumprod(1+cash)
approx <- (apply(1+ret,2,cumprod)-1) %*% t(H)
exact <- (growth-fund) %*% t(H)
daily <- (rbind(1,growth[-nrow(growth),])*ret) %*% t(H)
linked <- apply(daily/fund,2,cumsum)*fund
check("link daily excess PnL through cash",linked,exact)
check("two-day compounding",exact[2,]-approx[2,],
      drop(H %*% (cash[1]*ret[2,]+cash[2]*ret[1,])))
check("cash",100*(tail(fund,1)-1),.11,2)
check("terminal minus cash",exact[24,], c(-10.08,-1.50),2)
check("compounded daily excess",approx[24,], c(-10.07,-1.50),2)
for (path in list(approx,exact)) {
    y <- c(0,path[,2])
    check("peak",max(y),.18,2)
    check("drawdown",max(cummax(y)-y),1.68,2)
    stopifnot(d$date[j[which.max(y)-1]] == "2020-02-21",which.min(y)==25)
}
print(rbind(approximate=approx[24,],sum_of_daily=colSums(daily),terminal=exact[24,]))
replay <- rbind(-10*c(1,b19),-10*c(1,b20),r[days,],100*(apply(1+ret,2,prod)-1))
check("stress returns",replay,c(-10,-10,-8.12,-12.50,-35.49,
      -12.10,-13.60,-14.71,-15.40,-46.95, -4.10,-7.80,-6.16,-6.63,-36.44),2)
for (input in list(replay,rnd(replay,2))) {
    pnl <- input %*% t(H)/100
    check("stress PnL",pnl, c(-2.42,-2.75,-2.59,-3.12,-10.07,0,-.34,-.63,-.10,-1.50),2)
    check("daily multiples", sweep(pnl[3:4,],2,c(.2292,.1194),"/"), c(-11.3,-13.6,-5.3,-.9),1)
    check("loss percentages", c(-100*pnl[5,]/25,100*(1-pnl[5,2]/pnl[5,1])), c(40,6,85),0)
}
# Zero cash, zero daily idiosyncratic terms and fixed daily betas.
m <- c(.05,-.05)
path <- apply(1+outer(m,c(1,b19)),2,prod)-1
check("two-day hedged drift in dollars",drop(H %*% path)[2]*1e6,-3328.75,2)
print(cbind(single_period=D(b19)*path[1],buy_and_hold=drop(H %*% path)))
check("constant daily beta and two days", path[2], -.00366025)
cat("Recomputation finished.\n")
