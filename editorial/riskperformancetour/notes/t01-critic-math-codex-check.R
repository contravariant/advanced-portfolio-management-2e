#!/usr/bin/env Rscript
# From the book root: Rscript --vanilla editorial/riskperformancetour/notes/t01-critic-math-codex-check.R
# Base R. No downloads or file output. The v0 tag keeps the line numbers valid after revision.
# All regression inputs are percentage points. Portfolio calculations use decimal returns.
options(digits = 10, width = 122)
tag <- "riskperformancetour-v0"
chapter <- "chapter_tour_wiley_edited.tex"
tex <- if (nzchar(Sys.which("git")) && file.exists(".git")) {
  system2("git", c("show", paste0(tag, ":", chapter)), stdout = TRUE)
} else readLines(chapter, warn = FALSE)
stopifnot(length(tex) >= 582, grepl("Feb~19--Mar~23", tex[543], fixed = TRUE))
num <- function(s) {
  s <- gsub("(?<=[0-9]),(?=[0-9]{3}(?![0-9]))", "", s, perl = TRUE)
  as.numeric(unlist(regmatches(s, gregexpr("-?[0-9]+(?:\\.[0-9]+)?", s, perl = TRUE))))
}
cells <- function(lines) num(tex[lines])
section <- function(title) cat("\n--- ", title, " ---\n", sep = "")
flat <- function(x) if (is.matrix(x)) as.vector(t(x)) else as.numeric(x)
# Round ties away from zero, including the two hypothetical dollar losses in Table 3.10.
rnd <- function(x, dp = 0) sign(x) * floor(abs(x) * 10^dp + 0.5 + 1e-10) / 10^dp
check <- function(what, x, printed, dp = 0) {
  a <- flat(x)
  b <- flat(printed)
  stopifnot(length(a) > 0, length(a) == length(b), all(is.finite(c(a,b))), length(a) %% length(dp) == 0)
  bad <- abs(rnd(a, dp) - b) > 1e-8
  if (any(bad)) {
    print(data.frame(computed = a, printed = b, decimals = rep_len(dp, length(a)))[bad,,drop = FALSE])
    stop(what)
  }
  cat(sprintf("Matched %-55s %3d entries\n", what, length(a)))
}
near <- function(x, y, tol = 1e-10) {
  stopifnot(length(x) == length(y), all(is.finite(x)), all(is.finite(y)), max(abs(x - y)) < tol)
}
rss <- function(x) sqrt(sum(x^2))
vol <- function(x, w) sqrt(drop(crossprod(w, x %*% w)))
compound <- function(r) prod(1 + r) - 1
trading <- 252L

section("Source and units")
d <- read.csv("output/BAC_KO_AXUS4_daily_returns.csv", stringsAsFactors = FALSE)
stopifnot(identical(names(d), c("date","market_pct","bac_pct","ko_pct","bac_total_pct","ko_total_pct","usd_cash_pct")),
          !anyNA(as.Date(d$date)), all(diff(as.Date(d$date)) > 0), all(is.finite(as.matrix(d[-1]))))
year <- as.integer(substr(d$date, 1, 4))
m <- d$market_pct
cash <- d$usd_cash_pct
tot <- cbind(BAC = d$bac_total_pct, KO = d$ko_total_pct)
stk <- tot - cash
near(stk, as.matrix(d[c("bac_pct","ko_pct")]))
ret <- cbind(stk, Market = m) / 100
stopifnot(nrow(d) == 1259, identical(as.integer(table(year)), c(252L,251L,251L,252L,253L)))
print(table(year))
# Optional read-only overlap check against the factor archive used in Chapter 4.
ff <- sprintf("../../factordata/factor_returns_%d.csv", 2016:2020)
if (all(file.exists(ff))) {
  arch <- do.call(rbind, lapply(ff, function(f) {
    u <- read.csv(f, stringsAsFactors = FALSE)
    u[u$FactorName == "Market Intercept", c("date","Return")]
  }))
  ix <- match(d$date, arch$date)
  ok <- !is.na(ix)
  stopifnot(!anyDuplicated(arch$date), sum(ok) > 0)
  near(m[ok], arch$Return[ix[ok]])
  cat(sum(ok), "matching market observations through", max(d$date[ok]), "and", sum(!ok), "without a match in the archive\n")
} else cat("Optional factor archive absent. No external market comparison.\n")

section("Figure 3.1 and Tables 3.1-3.2")
fit <- function(i) {
  x <- m[i]
  y <- stk[i,,drop = FALSE]
  n <- length(x)
  sxx <- sum((x - mean(x))^2)
  b <- drop(crossprod(x - mean(x), y)) / sxx
  a <- colMeans(y) - b * mean(x)
  e <- y - outer(x, b) - rep(a, each = n)
  s <- sqrt(colSums(e^2) / (n - 2))
  t95 <- qt(0.975, n - 2)
  da <- t95 * s * sqrt(1/n + mean(x)^2 / sxx)
  db <- t95 * s / sqrt(sxx)
  r2 <- 1 - colSums(e^2) / ((n-1) * apply(y, 2, var))
  near(b, drop(cor(x,y)) * apply(y, 2, sd) / sd(x))
  near(r2, drop(cor(x,y))^2)
  near(colMeans(e), c(0,0))
  near(cov(e,x), c(0,0))
  near(cov(y), tcrossprod(b) * var(x) + cov(e))
  tab <- cbind(alpha = trading*a, aLow = trading*(a-da), aHigh = trading*(a+da),
               beta = b, bLow = b-db, bHigh = b+db, R2 = r2,
               marketSD = sd(x), residualSD = apply(e,2,sd))
  list(i = i, a = a, b = b, e = e, tab = tab, n = n, dates = range(d$date[i]))
}
period <- list("2018-2019" = year %in% 2018:2019)
for (t in 2016:2020) period[[as.character(t)]] <- year == t
fits <- lapply(period, fit)
pooled <- fits[[1]]
f18 <- fits[["2018"]]
f19 <- fits[["2019"]]
f20 <- fits[["2020"]]
stopifnot(pooled$n == 503, identical(pooled$dates, c("2018-01-02","2019-12-31")), f18$n == 251)
# Independent comparison with all cached estimates, only after fitting from the returns.
cache <- read.csv("output/BAC_KO_AXUS4_estimates.csv", stringsAsFactors = FALSE)
stopifnot(nrow(cache) == 12)
for (id in names(fits)) {
  f <- fits[[id]]
  c0 <- cache[cache$period == id,]
  stopifnot(identical(c0$ticker, colnames(stk)), all(c0$n == f$n),
            all(c0$start_date == f$dates[1]), all(c0$end_date == f$dates[2]))
  near(f$tab, as.matrix(c0[,6:14]))
}
print(do.call(rbind, Map(function(f, id) {
  x <- f$tab
  rownames(x) <- paste(id,rownames(x))
  x
}, fits, names(fits))), digits = 7)
check("3.1 estimates and 95% limits", f18$tab[,1:6], cells(99:102), c(1,1,1,2,2,2))
annual <- t(vapply(fits[-1], function(f) flat(f$tab[,c(1,4)]), numeric(4)))
check("3.2 annual regressions", cbind(2016:2020, annual), cells(115:119), c(0,1,2,1,2))
check("Line 145 pooled slopes and explained shares (%)", c(pooled$b, 100*pooled$tab[,"R2"]),
      c(1.13,0.44,51,17), c(2,2,0,0))
check("Line 143 volatility ratio times correlation", 2*0.5, 1)
cat("OLS t critical value, df 249:", qt(.975,249), "\n")
# Sensitivity check only. HC3 allows heteroskedasticity, not serial correlation.
X <- cbind(one = 1, m = m[f18$i])
A <- solve(crossprod(X))
leverage <- rowSums((X %*% A) * X)
hc <- t(vapply(1:2, function(j) {
  scores <- X * (f18$e[,j] / (1-leverage))
  V <- A %*% crossprod(scores) %*% A
  half <- qt(.975,f18$n-2)*sqrt(diag(V))
  coef <- c(f18$a[j],f18$b[j])
  flat(cbind(coef-half,coef+half)*c(252,1))
},numeric(4)))
rownames(hc) <- colnames(stk)
colnames(hc) <- c("aLow","aHigh","bLow","bHigh")
cat("2018 HC3 with the same t multiplier for comparison:\n")
print(hc)
cat("Annual sample changes in the estimates, BAC then KO:\n")
print(apply(annual[,c(2,4)], 2, diff))
cat("Correlations of next-year market with returns stripped of PRIOR-year market contributions:\n")
print(t(vapply(2017:2020, function(year_now) {
  f <- fits[[as.character(year_now)]]
  f0 <- fits[[as.character(year_now-1)]]
  x <- m[f$i]
  old <- stk[f$i,] - outer(x,f0$b)
  near(drop(cov(x,old)), (f$b - f0$b)*var(x))
  c(year = year_now, setNames(drop(cor(x,old)),colnames(stk)))
}, numeric(3))))
all.year <- do.call(rbind,lapply(fits[-1],function(f) f$tab))
cat("Ordinary 95% intervals excluding zero: alpha", sum(all.year[,2]*all.year[,3] > 0),
    "beta", sum(all.year[,5]*all.year[,6] > 0), "out of", nrow(all.year), "\n")

section("Check the two panels of the actual v0 vector figure")
# This R-generated PDF uses an unencrypted zlib stream, ticks in text, four Bezier arcs
# per marker and a separate stroke for each straight segment. No PDF library needed.
fig <- "figures/BACreg.pdf"
bytes <- readBin(fig, "raw", file.size(fig))
start <- grepRaw("stream\n", bytes, fixed = TRUE)[1] + 7L
end <- grepRaw("endstream", bytes, fixed = TRUE)[1] - 1L
pdf <- strsplit(rawToChar(memDecompress(bytes[start:end], "gzip")), "\n")[[1]]
point <- grep("^  [0-9.]+ [0-9.]+ m$", pdf)
stopifnot(length(point) == 2*pooled$n, all(pdf[point + 5L] == "f"))
# Average the leftmost and rightmost points on each circle to obtain its center.
centers <- t(vapply(point, function(i) (num(pdf[i]) + num(pdf[i+2])[5:6]) / 2, numeric(2)))
labels <- sub(".* Tm \\(([-0-9.]+)\\) Tj$", "\\1", grep(" Tm \\([-0-9.]+\\) Tj$", pdf, value = TRUE))
xt <- pretty(m[pooled$i], n = 6)
yt <- pretty(as.vector(stk[pooled$i,]), n = 6)
lines <- t(vapply(grep(" m .* l  S$", pdf, value = TRUE), num, numeric(4)))
diagonal <- lines[lines[,1] != lines[,3] & lines[,2] != lines[,4],,drop = FALSE]
stopifnot(nrow(diagonal) == 2, length(labels) == 2*(length(xt)+length(yt)+3))
for (j in 1:2) {
  key <- c(xt, yt, pooled$b[j], 2, pooled$tab[j,"R2"])
  lab <- as.numeric(labels[(j-1)*length(key) + seq_along(key)])
  check(paste("Panel",j,"ticks, beta and R-squared label"), key, lab, 2)
  # Retrieve that panel's clip rectangle in PDF points.
  clip <- max(which(grepl(" re W n$", pdf) & seq_along(pdf) < point[1+(j-1)*pooled$n]))
  rect <- num(pdf[clip])
  px <- function(x) rect[1] + (x-min(xt))*rect[3]/diff(range(xt))
  py <- function(y) rect[2] + (y-min(yt))*rect[4]/diff(range(yt))
  dots <- centers[(j-1)*pooled$n + seq_len(pooled$n),]
  err <- max(abs(dots - cbind(px(m[pooled$i]),py(stk[pooled$i,j]))))
  ends <- flat(cbind(px(range(xt)),py(pooled$a[j] + pooled$b[j]*range(xt))))
  line.err <- max(abs(diagonal[j,] - ends))
  cat(colnames(stk)[j], nrow(dots), "markers. Maximum errors in PDF points (coordinates, fitted line):", err, line.err, "\n")
  stopifnot(err < .00501, line.err < .00501)
}

section("Section 3.4, Table 3.3 and the published inputs")
sales <- cells(163)
variable <- cells(164)
fixed <- cells(165)
ratio <- 1 - 0.10
profit <- sales - variable - fixed
new.profit <- ratio * (sales - variable) - fixed
dol <- (sales - variable) / profit
check("3.3 profit, volume and profit decline (%)",
      c(profit, ratio*100, new.profit, 100*(1 - new.profit/profit)), cells(c(166,168,169)))
check("Contribution margins, DOL and relative loss",
      c(sales-variable, dol, (profit[2]-new.profit[2]) / (profit[1]-new.profit[1])),
      c(30,60,1.5,3,2), 1)
near(dol * (ratio-1), new.profit / profit - 1)
E <- 100
D <- 150
asset <- .60
debt <- .10
equity <- ((D+E)*asset - D*debt)/E
check("D/E, equity and all-equity competitor", c(D/E, equity, (100*1.20-0*debt)/100), c(1.5,1.35,1.20), 2)
near(equity, asset + (D/E)*(asset-debt))
Tyr <- c(1,10)
pv5 <- 100 / 1.05^Tyr
pv6 <- 100 / 1.06^Tyr
print(cbind(Tyr,pv5,pv6,loss.pct = 100*(1-pv6/pv5)))
check("Duration losses (%)", 100*(1-pv6/pv5), c(.94,9.04), 2)
# Transcribed published statistics, not re-estimates of the authors' underlying samples.
check("Mandelker-Rhee Table 2 I-III R2 range (%)", 100*range(.43,.38,.48), c(38,48))
check("Mensah Table 4 A and B sums (%)", 100*c(.654+.060+.055, .450+.110+.050), c(77,61))
check("Campbell-Mei Table 1 betas", c(1.122,.853), c(1.12,.85), 2)
check("Hamada Table I means", c(.9190,.7030), c(.919,.703), 3)

section("Insight 3.1 and Table 3.4")
stats <- function(v) c(mean = mean(v), sd = sd(v), loss3 = 3*sd(v)-mean(v), count = sum(scale(v) <= -3),
                        low = min(v), z = min(scale(v)), meanAbsOverSD = mean(abs(v))/sd(v))
tails <- t(apply(100*ret, 2, stats))
print(tails)
print(setNames(d$date[apply(ret,2,which.min)],colnames(ret)))
r15 <- vapply(15:nrow(d), function(t) {
  ix <- (t-14):t
  100*(compound(tot[ix,1]/100) - compound(cash[ix]/100))
}, numeric(1))
print(c(overlapping = length(r15), mean15 = mean(r15), sd15 = sd(r15), ratio = sd(r15)/mean(r15)))
check("BAC 1- and 15-day moments, window count and SD/mean",
      c(tails["BAC",1:2], mean(r15), sd(r15), length(r15), sd(r15)/mean(r15)),
      c(.07,2.20,1.17,8.03,1245,7), c(2,2,2,2,0,0))
check("BAC and KO losses 3 SD below mean (%)", tails[1:2,"loss3"], c(6.52,3.74), 2)
check("Normal and Laplace lower tails at -3 SD (%)",
      100*c(pnorm(-3), exp(-3*sqrt(2))/2), c(.135,.72), c(3,2))
p <- c(.05,.01,.005,.001)
student <- function(nu) -qt(p,nu) * sqrt((nu-2)/nu)
multipliers <- cbind(pct = 100*p, normal = -qnorm(p), laplace = -log(2*p)/sqrt(2), t5 = student(5), t4 = student(4))
print(multipliers)
check("Insight 3.1 all tail probabilities and multipliers", multipliers, cells(248:251), 1)
z <- c(1,2,2.5,3)
prob <- pnorm(-z)
normal <- cbind(z, pct = 100*prob, oneYear = trading*prob, fiveYears = 5*trading*prob)
print(normal)
check("3.4 probabilities and expected event counts", normal, cells(272:275), c(1,3,2,2))
check("Approximate probabilities and one-year count", c(100*prob[1:2],trading*prob[1]), c(16,2.3,40), c(0,1,0))
check("Five-year 3 SD counts and minima (BAC, KO, market)",
      tails[,c("count","low")], c(9,-15.40,14,-9.67,12,-12.50), c(0,2))
stopifnot(tails["Market","z"] < -10)
cat("Expected under a fixed normal law on 1,259 days:", nrow(d)*pnorm(-3),
    "\nObserved/expected:", tails[,"count"]/(nrow(d)*pnorm(-3)), "\n")
# If the sample itself supplies both cutoffs, the iid Gaussian centered vector
# has a uniform direction in the (n-1)-dimensional zero-sum subspace.
# Each coordinate axis projects into that subspace with length sqrt((n-1)/n).
# The sample SD divides the centered norm by sqrt(n-1). Thus n*Z_i^2/(n-1)^2
# is Beta(1/2,(n-2)/2) for the internally standardized observation Z_i.
n.obs <- nrow(d)
fitted.count <- n.obs*pbeta(9*n.obs/(n.obs-1)^2, .5, (n.obs-2)/2, lower.tail = FALSE)/2
cat("Expected with sample mean and SD estimated on these same iid Gaussian days:",fitted.count,"\n")
check("Three-SD expected counts, known versus estimated scale",
      c(n.obs*pnorm(-3),fitted.count), c(1.7,1.7), 1)
# Printed numbers versus full precision for the 3 SD BAC loss.
cat("BAC from rounded inputs (%)", 3*2.20-.07, "versus full", tails["BAC","loss3"], "\n")
check("3 SD losses with three decimals of input (%)",
      3*rnd(tails[1:2,"sd"],3)-rnd(tails[1:2,"mean"],3), c(6.52,3.74), 2)

section("Tables 3.5-3.7, Figure 3.3 and Procedure 3.1")
# Right triangle in drawing units. The outer square is translated in its normal direction.
xy <- cells(321:322)
hyp <- rss(xy)
offset <- cells(323) * rev(xy) / hyp
along <- c(xy[1],-xy[2])
across <- rev(xy)
origin <- c(0,xy[2]) + offset
vertices <- rbind(origin, origin+across, origin+across+along, origin+along)
sides <- diff(rbind(vertices,origin))
near(rss(offset), .10)
near(rowSums(sides * sides[c(2:4,1),]), rep(0,4))
near(rowSums(sides^2), rep(hyp^2,4))
near(abs(det(rbind(along,across))), sum(xy^2))
print(c(legs = xy, hypotenuse = hyp, areas = c(xy^2, hyp^2), offset = offset, angle = -atan2(xy[2],xy[1])*180/pi))

# Dollar amounts in millions unless explicitly converted to thousands or dollars.
beta19 <- c(f19$b,1)
sig19 <- c(f19$tab[,"residualSD"],0)/100
sm19 <- sd(m[f19$i])/100
check("3.5 inputs", c(beta19[1],100*sm19,100*sig19[1],10), cells(300:303), 2)
check("3.6 inputs", c(beta19,100*sm19,100*sig19,10,5,10), cells(366:369), 2)
beta <- cells(366)
sig <- cells(368)/100
sm <- cells(367)/100
h <- cells(369)
capital <- sum(h)
B <- sum(h*beta)
sys <- abs(B)*sm
idio <- rss(h*sig)
total <- rss(c(sys,idio))
check("BAC dollar beta (M), component and total SD (K)",
      c(h[1]*beta[1],1000*c(h[1]*beta[1]*sm, h[1]*sig[1], rss(h[1]*c(beta[1]*sm,sig[1])))),
      c(12.10,98.0,108.0,145.8), c(2,1,1,1))
check("Portfolio betas, base, percentage beta", c(h*beta,B,capital,B/capital),
      c(12.10,2.05,10,24.15,25,.966), 3)
check("Market, BAC/KO residuals, aggregate and total (K)", 1000*c(sys,h[1:2]*sig[1:2],idio,total),
      c(195.6,108,51,119.4,229.2), 1)
rho <- c(cor(f19$e)[1,2], cor(f20$e)[1,2])
check("2019 and 2020 residual correlations", rho, c(-.177,.223), 3)
emp.idio <- vol(cov(f19$e/100), h[1:2])
emp.sys <- abs(sum(h*beta19))*sm19
emp.total <- rss(c(emp.sys,emp.idio))
near(emp.total, sd(drop(ret[f19$i,] %*% h)))
near(emp.idio^2, sum((h*sig19)^2) + 2*prod(h[1:2]*sig19[1:2])*rho[1])
print(rbind(rounded.independent = c(marketK = sys*1000, residualK = idio*1000, totalK = total*1000, marketShare = (sys/total)^2),
            unrounded.empirical = c(1000*c(emp.sys,emp.idio,emp.total), (emp.sys/emp.total)^2)))
print(rho)
check("Full-precision residual and total SD (K)", 1000*c(emp.idio,emp.total), c(111.2,224.8), 1)
# Isolate the covariance effect by keeping the full 2019 inputs fixed.
cat("2019 unrounded inputs with residual covariance suppressed, K:", 1000*rss(h*sig19), 1000*rss(c(h*sig19,emp.sys)), "\n")
N <- c(1,10,100,1000)
specific <- 1e8*.01/sqrt(N)
market <- rep(1e8*.01,length(N))
share <- specific^2/(specific^2+market^2)
near(share, 1/(N+1))
check("3.7 N, residual SD (M or K), market SD (M), shares (%)",
      cbind(N,specific/c(1e6,rep(1e3,3)),market/1e6,100*share), cells(411:414),
      c(rep(c(0,0,0,2),3),0,1,0,2))
longshort <- rep(c(1,-1),each = 50)
check("100 stocks long-short, long/short/gross/beta M, risk K, share %",
      c(sum(pmax(longshort,0)),sum(pmin(longshort,0)),sum(abs(longshort)),sum(longshort),
        1000*rss(.01*longshort),100*rss(.01*longshort)^2/(rss(.01*longshort)^2 + (sum(longshort)*.01)^2)),
      c(50,-50,100,0,100,100))
print(cbind(N,specific,market,share))

section("Table 3.8, close-to-close reset. Amounts in dollars")
pair <- c(-1,1)*1e6
attribute <- function(t, use.printed = FALSE, lag = 1L) {
  ix <- year == t
  slope <- fits[[as.character(t-lag)]]$b
  if (use.printed) slope <- rnd(slope, 2)
  market.pnl <- sum(pair*slope) * ret[ix,3]
  total.pnl <- drop(ret[ix,1:2] %*% pair)
  near(total.pnl, drop(tot[ix,] %*% pair)/100, 1e-8)
  idio.pnl <- drop((ret[ix,1:2] - outer(ret[ix,3], slope)) %*% pair)
  near(total.pnl, market.pnl+idio.pnl, 1e-8)
  cbind(market = market.pnl, specific = idio.pnl, total = total.pnl)
}
attr18 <- attribute(2018)
attr19 <- attribute(2019)
opening <- sum(pair*fits[["2017"]]$b)
check("Opening short and long beta exposures, net (M)",
      c(pair*fits[["2017"]]$b,opening)/1e6, c(-1.85,.13,-1.72), 2)
jan <- 100*ret[d$date == "2018-01-02",c(3,2,1)]
check("January 2 returns (%)", jan, c(.776,-.76,1.27), c(3,2,2))
check("January 2 attribution ($)", attr18[1,], c(-13347,-6936,-20283))
cat("Exact beta ($) and market / KO / BAC returns (%):", opening,jan,"\n")
print(attr18[1,])
jm <- -1.72e6*.00776
jt <- 1e6*(-.0076-.0127)
cat("From only the printed inputs ($):", jm, jt-jm, jt, "\n")
jt4 <- 1e4*(rnd(jan[2],4)-rnd(jan[3],4))
check("January 2 using four decimals for KO and BAC (%)", c(jm,jt4-jm,jt4), c(-13347,-6936,-20283))
pair.table <- function(...) {
  a <- rbind("2018" = colSums(attribute(2018,...)), "2019" = colSums(attribute(2019,...)))
  rbind(a, both = colSums(a))
}
pairs <- pair.table()
print(pairs)
check("3.8 attribution in K", pairs/1000, c(cells(437)[-1],cells(438)[-1],cells(440)), 1)
check("Prose full-period PnL and stock-specific PnL ($)", pairs[3,c(3,2)], c(4300,87400), -2)
cat("Prior-year slopes rounded at input, then current-year slopes as a hindsight diagnostic:\n")
print(pair.table(use.printed = TRUE))
print(pair.table(lag = 0))

section("Sections 3.7-3.8, Table 3.9 and Procedure 3.2")
real <- 100*((1 + 10/100)/(1 + 2.9/100) - 1)
cat(2018-1926+1,"years, real annualized percent from printed compound rates:",real,"\n")
check("SBBI arithmetic",real,6.9,1)
splits <- c((sys/total)^2,(idio/total)^2,(emp.sys/emp.total)^2,(emp.idio/emp.total)^2)
check("Variance splits (%)",100*splits,c(72.8,27.2,75.6,24.4),1)
gap <- abs(B/capital-1)
te.market <- gap*sm
te <- rss(c(te.market,idio/capital))
print(c(betaGap = gap, dailyMarketPct = 100*te.market, annualIdioM = idio*sqrt(trading),
        annualIdioPct = idio*sqrt(trading)/capital*100, annualTEPct = 100*sqrt(trading)*te))
check("Tracking error inputs and results", c(gap,100*te.market,idio*sqrt(trading),100*sqrt(trading)*c(idio/capital,te)),
      c(.034,.028,1.90,7.58,7.60), c(3,3,2,2,2))
trade <- -B/beta[3]
hedged <- h + c(0,0,trade)
books <- rbind(unhedged = h, hedged = hedged)
check("3.9 inputs and holdings", c(beta,100*sm,100*sig,hedged), cells(502:505), 2)
check("Stocks' dollar beta, trade, final beta, net, weighted beta, gross values",
      c(sum(h[1:2]*beta[1:2]),trade,sum(hedged*beta),sum(hedged),weighted.mean(beta[1:2],h[1:2]),
        sum(abs(h)),sum(abs(hedged)),sum(abs(h[1:2]))),
      c(14.15,-24.15,0,.85,.943,25,29.15,15),3)
b20 <- c(rnd(f20$b,2),1)
check("2020 hindsight dollar beta (M)",sum(b20*hedged),3.35,2)
cat("Same holdings at unrounded 2019 and 2020 slopes (M):",sum(hedged*beta19),sum(hedged*c(f20$b,1)),"\n")
cat("GMV counterexample in M. Same stocks, initial 20M short market, required buy and change in gross:",
    20 + hedged[3], abs(hedged[3]) - 20,"\n")
check("Line 567 flat market and 1% market move (K)", B*c(0,.01)*1000, c(0,241.5), 1)

section("Table 3.10. Fixed opening positions for each separate scenario")
# Both hypothetical shocks assume the entire stock-specific return (alpha plus surprise) is zero.
shock <- -.10
stress <- shock*rbind("2019" = drop(books %*% beta), "2020" = drop(books %*% b20))
print(stress)
check("3.10 fixed-beta -10% scenarios, M", stress, c(cells(539)[3:4],cells(540)[3:4]), 2)
check("Stress market loss on hedge, K", -stress[2,2]*1000, 335)
cat("If only epsilon is set to zero, daily alpha additions in dollars:\n")
alpha.dollars <- function(a) 1e6*drop(a %*% h[1:2])/(100*trading)
alpha.annual <- annual[4:5,c(1,3)]
alpha.rounded <- alpha.dollars(rnd(alpha.annual,1))
print(cbind(table3.2 = alpha.rounded, full = alpha.dollars(alpha.annual)))
check("Daily alpha from the rounded annual estimates ($)", alpha.rounded, c(4802,-13651))
baseSD <- sqrt((books %*% beta * sm)^2 + (books^2 %*% sig^2))
near(baseSD, c(total,idio))
check("3.10 daily model SD (K)", 1000*baseSD, c(229.2,119.4), 1)
days <- c("2020-03-09","2020-03-16")
daily <- ret[match(days,d$date),,drop = FALSE]
rownames(daily) <- days
pnl <- daily %*% t(books)
multiple <- sweep(pnl,2,c(.2292,.1194),"/")
one.day <- cbind(daily[,c(3,1,2)]*100,U = pnl[,1],U.sd = multiple[,1],H = pnl[,2],H.sd = multiple[,2])
print(one.day)
check("3.10 single-day returns (%), PnL (M), multiples", one.day,
      c(cells(541)[3:9],cells(542)[3:9]), c(1,1,1,2,1,2,1))
check("March 9 hedged loss (K)", -pnl[1,2]*1000, 630)
ordinary.losses <- 12 * rnd(baseSD[1]*1000,1)/1000
check("Twelve separate one-SD losses using the quoted SD (M)",ordinary.losses,2.7504,4)
stopifnot(ordinary.losses > -pnl[1,1])
reduced <- function(decimals) {
  returns <- rnd(daily*100,decimals)
  profit <- (returns/100) %*% t(books)
  ratios <- sweep(profit,2,c(.2292,.1194),"/")
  cbind(returns[,c(3,1,2)], U = profit[,1], U.sd = ratios[,1], H = profit[,2], H.sd = ratios[,2])
}
cat("Replaying with the printed one-decimal returns, then with two decimals:\n")
print(reduced(1))
print(reduced(2))
stopifnot(rnd(reduced(1)[2,"H.sd"],1) == -.8, rnd(one.day[2,"H.sd"],1) == -.9)
check("PnLs and multiples from two-decimal inputs", reduced(2)[,4:7],
      c(cells(541)[6:9],cells(542)[6:9]), c(2,1,2,1))

section("Distinguish two compounding rules, two windows, and endpoint versus peak loss")
index <- which(d$date >= "2020-02-19" & d$date <= "2020-03-23")
stopifnot(length(index) == 24, d$date[index[1]-1] == "2020-02-18", all(diff(index)==1))
growth <- function(r) apply(1+r,2,cumprod)
replay <- function(ix, detail = TRUE) {
  cf <- cash[ix]/100
  ex <- ret[ix,]
  # Stocks use total returns. Under line 356 the ideal market earns m + cash.
  tr <- cbind(tot[ix,]/100, Market = ex[,3]+cf)
  near(tr-cf, ex)
  gf <- cumprod(1+cf)
  printed.rule <- growth(ex)-1
  separate <- growth(tr)-gf
  gross <- growth(tr)-1
  tab <- function(z) {
    last <- z[nrow(z),]
    loss <- drop(books %*% last)
    c(100*last,loss,lossPct = -100*loss[[1]]/capital, avoidedPct = 100*(1-loss[[2]]/loss[[1]]))
  }
  end <- rbind(dailyExcessProduct = tab(printed.rule), separateCash = tab(separate), totalReturn = tab(gross))
  dates <- d$date[c(ix[1]-1,ix)]
  cat("Closes", dates[1], "to",tail(dates,1), ",", length(ix), "returns. Cash return (%):",100*(tail(gf,1)-1),"\n")
  print(end)
  # Independently roll financed PnL and signed market values through the path.
  value <- books
  earned <- c(0,0)
  correct <- separate %*% t(books)
  for (i in seq_along(ix)) {
    earned <- earned*(1+cf[i]) + drop(value %*% ex[i,])
    near(earned,correct[i,])
    value <- sweep(value,2,1+tr[i,],"*")
  }
  if (detail) {
    draw <- function(r) {
      path <- rbind(c(0,0),r %*% t(books))
      do.call(rbind, lapply(1:2, function(j) {
        v <- path[,j]
        change <- v - cummax(v)
        k <- which.min(change)
        top <- which.max(v[1:k])
        data.frame(book = rownames(books)[j], peak = dates[top], trough = dates[k],
                   peakM = v[top], troughM = v[k], drawdownM = -change[k])
      }))
    }
    cat("Drawdowns in dollar PnL, daily-excess product then separate cash:\n")
    print(draw(printed.rule))
    print(draw(separate))
    # The change of cumulative excess gain includes cash accrual on prior excess gain.
    opening <- rbind(rep(1,3), growth(tr)[-length(ix),,drop = FALSE])
    daily.by.asset <- opening * ex
    daily.gain <- daily.by.asset %*% t(books)
    prior.gain <- rbind(c(0,0), correct[-length(ix),,drop = FALSE])
    near(correct-prior.gain, daily.gain + prior.gain*cf)
    cat("Daily excess contribution per opening dollar (%), then PnLs (M):\n")
    print(rbind(noAccrual = c(100*colSums(daily.by.asset),colSums(daily.gain)),
                withAccrual = c(100*separate[length(ix),],correct[length(ix),])))
    near(colSums(daily.by.asset * (tail(gf,1)/gf)),separate[length(ix),])
    near(colSums(daily.gain * (tail(gf,1)/gf)),correct[length(ix),])
    cat("Opening positions after drift times the two days' excess returns, M:",
        daily.gain[match(days,d$date[ix]),2], "\n")
    cat("Hedged PnL changes for the two March days on drifting positions, M:",
        diff(c(0,correct[,2]))[match(days,d$date[ix])],"\n")
    cat("24-day fitted slopes (hindsight):", fit(ix)$b, "\n")
    cat("KO counterfactual, daily beta .41, zero stock-specific return, separate cash (%):",
        100*(compound(cf+beta[2]*ex[,3])-compound(cf)), "\n")
    cat("Illustrative full-year 2020/2019 beta ratios:", f20$b/f19$b, "\n")
  }
  end
}
out <- replay(index)
check("3.10 via the product of daily excess growth factors",
      out[1,c(3,1,2,4,5)], c(-35.5,-46.9,-36.4, cells(543)[5:6]), c(1,1,1,2,2))
check("Rounded fraction avoided (%)", out[1:2,7], c(85,85))
stopifnot(all(out[1:2,6] > 40))
cat("DIFFERENCE from the chapter's separate-cash rule. Corrected displayed row (market, BAC, KO %, then M):\n")
print(rnd(out[2,c(3,1,2,4,5)], 2))
stopifnot(abs(out[2,4]-out[1,4]) > .01)
check("Two decimal percentage inputs recover corrected PnL (M)",
      drop(books %*% (rnd(out[2,1:3],2)/100)), rnd(out[2,4:5],2), 2)
cat("Alternative if the opening mark is the February 19 close:\n")
invisible(replay(index[-1],FALSE))
cat("\nCompleted. A match for the daily-excess product diagnoses the error. It does not validate that convention.\n")
