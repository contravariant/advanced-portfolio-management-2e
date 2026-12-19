# Run from the book root with Rscript --vanilla editorial/multifactor/notes/t06-verify-codex-check.R
# Read the reviewed tag, the Chapter 3 sample and the annual CSVs named in the
# changelog. No packages, downloads or output files. Units are percent, $M, $K.
options(digits = 9)
tex <- system2("git", c("show", "multifactor-v1:chapter_factorintro_wiley.tex"), stdout = TRUE)
stopifnot(length(tex) == 782L, grepl("chapter{An Introduction", tex[1], fixed = TRUE))
close_enough <- function(actual, target, tol = 1e-8) {
  stopifnot(length(actual) == length(target), max(abs(as.numeric(actual) - as.numeric(target))) <= tol)
}
fields <- function(lines) {
  s <- gsub("\\&", "@", tex[lines], fixed = TRUE)
  parts <- do.call(rbind, strsplit(s, "&", fixed = TRUE))
  parts[] <- trimws(gsub("@", "&", parts, fixed = TRUE))
  parts
}
numbers <- function(m) {
  matrix(as.numeric(gsub("[^0-9.-]", "", m)), nrow(m), ncol(m))
}
stocks <- function(lines) {
  tab <- fields(lines)
  stopifnot(all(tab[,1] == LETTERS[1:10]))
  numbers(tab[,-1])
}
points_in <- function(line) {
  s <- sub(".*coordinates \\{", "", tex[line])
  coords <- regmatches(s, gregexpr("\\([^()]+\\)", s))[[1]]
  do.call(rbind, strsplit(gsub("[()]", "", coords), ",", fixed = TRUE))
}

# Episodes 1-3 and 5. Treat the displayed logs as the actual inputs.
t1 <- stocks(125:134)
t2 <- stocks(156:165)
t3 <- stocks(191:200)
t5 <- stocks(408:417)
cap <- t1[,1]
x <- t1[,2]
v <- t1[,3]
h <- t2[,1]
r <- t3[,2]
close_enough(round(log10(cap), 1), x)
close_enough(c(mean(x), sd(x), mean(v), sd(v)), c(1.5, .4, .6, .2))
B <- cbind(Country = 1, Size = drop(scale(x)), Value = drop(scale(v)))
close_enough(B, t1[,4:6])
close_enough(cbind(B[,-1], h * B[,-1]), t2[,2:5])
close_enough(crossprod(B), matrix(c(10,0,0, 0,9,-3, 0,-3,9), 3))
left <- function(X, W = diag(nrow(X))) solve(crossprod(X, W %*% X), t(X) %*% W)
A <- left(B)
P <- B %*% A
b <- drop(crossprod(B, h))
f <- drop(A %*% r)
u <- drop(r - B %*% f)
pnl <- 10 * b * f
close_enough(A %*% B, diag(3))
close_enough(cbind(r, t(A) %*% diag(c(1,24,24))), t5)
close_enough(c(sum(abs(h)), b), c(90, 10, -25, 87.5))
close_enough(cbind(h, r, B %*% f, u, 10 * h * u), t3)
close_enough(cbind(b, f, pnl), numbers(fields(215:217)[,-1]))
close_enough(c(sum(pnl), 10*sum(h*u), 10*sum(h*r)), c(255, -65, 190))
close_enough(c(mean(r[1:5]), mean(r[6:10])), c(.70,.40))
rawlog <- cbind(1, scale(log10(cap)), B[,3])
cat("Unrounded logs: Size exposure, Size PnL and 24 times A's Size weight\n")
print(c(crossprod(h, rawlog[,2]), 10 * sum(h*rawlog[,2]) * (left(rawlog) %*% r)[2],
        24 * left(rawlog)[2,1]))

# Episode 4 and Procedure 4.1. Use the volatilities and correlations in line 243.
sd_f <- c(1, .3, .4)
rho <- matrix(c(1,0,-.25, 0,1,.5, -.25,.5,1), 3)
F0 <- diag(sd_f) %*% rho %*% diag(sd_f)
D <- diag(rep(c(2, 1.5, 1), c(3,4,3))^2)
Sigma <- B %*% F0 %*% t(B) + D
risk <- function(x, S, y=x) 100 * drop(crossprod(x, S %*% y))
vf <- risk(b,F0)
ve <- risk(h,D)
vt <- risk(h,Sigma)
close_enough(c(vf,ve,vt), c(94375,274375,368750))
close_enough(c(sqrt(vf),sqrt(ve),sqrt(vt),100*ve/vt), c(307.2,523.8,607.2,74.4), .05)
close_enough(c(sqrt(risk(b[-1], F0[-1,-1])), 10*sqrt(sum((b*sd_f)^2))), c(319.2,371.7), .05)
cat("Standalone SDs and variance allocation with half of each cross term\n")
print(rbind(sd = 10*abs(b)*sd_f, contribution = 100*b*drop(F0 %*% b)))
cat("Model variances and variances after fitting raw returns with OLS ($K squared)\n")
hf <- drop(crossprod(P, h))
hu <- h-hf
fitted <- c(risk(hf,Sigma), risk(hu,Sigma), 2*risk(hf,Sigma,hu))
close_enough(sum(fitted), vt)
close_enough((diag(10) - P) %*% rep(1,10), rep(0,10))
print(rbind(model = c(vf, ve, 0), fitted = fitted))
noise <- sqrt(diag(A %*% D %*% t(A)))
close_enough(noise[3], .57, .005)
fw <- drop(left(B, solve(D)) %*% r)
close_enough(fw, c(.62,-.20,-.01), .005)
cat("OLS and inverse-variance weighted regressions, with their two PnLs\n")
attrib <- function(g) c(g, factorPnL = 10*sum(b*g), idioPnL = 10*sum(h*(r-B%*%g)))
print(rbind(OLS = attrib(f), WLS = attrib(fw)))
cat("Value noise SD (%) and exposures of the constrained Banks portfolio\n")
bank <- rep(c(1,0), each=5)
print(c(noise[3], crossprod(cbind(1,bank,1-bank), (2*bank-1)/10)))

# Benchmark exercise. A and the equal-weight ten-stock benchmark.
benchmark <- rep(.1,10)
factorPart <- B %*% F0 %*% t(B)
beta_A <- function(V) drop((V %*% benchmark)[1] / crossprod(benchmark, V %*% benchmark))
close_enough(c(beta_A(factorPart), beta_A(Sigma)), c(.85, 1.25/1.24))
print(c(factorOnly=beta_A(factorPart), fullBeta=beta_A(Sigma)))
# A low benchmark specific variance alone need not suffice for accuracy.
# 100 identical unit loadings, unit factor variance, one specific variance of 10.
weights <- rep(.01, 100)
V100 <- matrix(1,100,100)
V100[1,1] <- V100[1,1]+10
close_enough((V100 %*% weights)[1]/drop(crossprod(weights, V100 %*% weights)), 1.1/1.001)

# Episode 6 and Figure 4.5. Recover the coordinate maps independently by regression.
B2 <- cbind(1, x, v)
B3 <- cbind(B[,1:2], Value = B[,3]+B[,2]/3)
table6 <- numbers(fields(458:461)[,-1])
for (i in 1:3) {
  design <- list(B, B2, B3)[[i]]
  Ai <- left(design)
  C <- Ai %*% B
  Fi <- C %*% F0 %*% t(C)
  gi <- drop(Ai %*% r)
  bi <- drop(crossprod(design, h))
  money <- 10 * bi * gi
  si <- sqrt(diag(Fi))
  close_enough(design %*% C, B)
  close_enough(design %*% gi, B %*% f)
  close_enough(design %*% Fi %*% t(design) + D, Sigma)
  close_enough(c(sum(money),risk(bi,Fi)), c(255,vf))
  close_enough(c(money, sum(money), 10*sum(h*u)), as.numeric(points_in(495+i)[,2]), .05)
  if (i <= 2) {
    # Line 461 prints signed products. Compare as signed, not as standard deviations.
    block <- table6[, (i-1)*3 + 1:3]
    close_enough(rbind(gi,bi,money), block[1:3,])
    close_enough(10*bi*si, block[4,], .05)
  }
  if (i == 2) {
    close_enough(C, matrix(c(1,0,0, -3.75,2.5,0, -3,0,5), 3))
    close_enough(si, c(2.38,.75,2), .005)
    close_enough(cov2cor(Fi)[lower.tri(Fi)], c(-.73,-.85,.5), .005)
    cat("Raw model fit at B/P zero for a $1B and a $1 firm (%)\n")
    print(gi[1] + gi[2] * c(0,-9))
  }
  if (i == 3) {
    close_enough(Ai[3,], A[3,])
    close_enough(Ai[2,], A[2,] - A[3,]/3)
    close_enough(crossprod(design[,2], design[,3]), 0)
    cat("Model III fitted returns, exposures and PnLs\n")
    print(rbind(gi,bi,money))
  }
}

# FAQ, sample and theoretical checks.
sample3 <- read.csv("output/BAC_KO_AXUS4_daily_returns.csv", stringsAsFactors=FALSE)
stopifnot(nrow(sample3)==1259L, !anyDuplicated(sample3$date))
ratios <- sapply(sample3[c("market_pct","bac_pct","ko_pct")], function(z) mean(abs(z))/sd(z))
close_enough(ratios, c(.59,.65,.63), .005)
print(ratios)
s <- c(.01,.03)
annual <- 100*rbind(linear=sqrt(252)*s, compound=sqrt(expm1(252*log1p(s^2))))
close_enough(annual[,1], c(15.87,15.97), .005)
close_enough(annual[,2], c(47.6,50.4), .05)
print(annual)
close_enough(252*6.5*c(1,6), c(1638,9828))
close_enough(1.96*30/sqrt(c(1,25)), c(59,12), .5)

# Section 4.7.6. CSV returns are percent. Do not infer the product name from
# the agreement of one column. The scale on day t uses t-63 through t-1.
files <- sprintf("../../factordata/factor_returns_%d.csv", 1998:2020)
d <- do.call(rbind, lapply(files, read.csv, stringsAsFactors=FALSE))
dates <- sort(unique(d$date))
nms <- sort(unique(d$FactorName), method="radix")
A0 <- matrix(NA_real_, length(dates), length(nms), dimnames=list(dates,nms))
A0[cbind(match(d$date, dates), match(d$FactorName, nms))] <- d$Return
stopifnot(length(A0)==nrow(d), all(is.finite(A0)), all(dim(A0)==c(5699L,82L)),
          identical(range(dates), c("1998-01-02","2020-08-25")))
common <- intersect(dates, sample3$date)
stopifnot(length(common)==1170L)
close_enough(A0[common,"Market Intercept"], sample3$market_pct[match(common,sample3$date)], 0)
market <- A0[,"Market Intercept"]
month_sd <- tapply(market, substr(dates,1,7), sd)
print(c(month_sd[c("2008-09","2016-11","2020-03")], median_full=median(head(month_sd,-1))))
scale_day <- function(x) {
  n <- length(x)
  lag_sum <- function(u) diff(c(0,cumsum(u[-n])), lag=63)
  x[-seq_len(63)] / sqrt((lag_sum(x^2)-lag_sum(x)^2/63)/62)
}
Y <- apply(A0, 2, scale_day)
Tn <- nrow(Y)
stopifnot(Tn == 5636L, all(is.finite(Y)))
kurt <- function(x) {
  y <- scale(x, scale=FALSE)
  colMeans(y^4)/colMeans(y^2)^2
}
whiten <- function(y) {
  z <- scale(y, scale=FALSE)
  eig <- eigen(crossprod(z)/nrow(z), symmetric=TRUE)
  z %*% eig$vectors %*% diag(1/sqrt(eig$values)) %*% t(eig$vectors)
}
rotate <- function(a) {
  x <- a*pi/180
  cbind(c(cos(x),sin(x)), c(-sin(x),cos(x)))
}
# Direct rotations for Figure 4.6. Independently expand the two fourth powers
# as a constant + u cos(4 theta) + v sin(4 theta) for extrema and resampling.
coeff <- function(z) {
  x <- z[,1]
  y <- z[,2]
  c(.75*mean((x*x+y*y)^2), .25*mean((x*x-y*y)^2-4*x*x*y*y), mean(x*y*(x*x-y*y)))
}
# A sensitivity check, not a reconstruction of the unspecified original seed.
# Joint, overlapping, noncircular moving blocks of pre-scaled observations.
# Recenter and rewhiten each resample. R 4.6.1, type-7 percentile endpoints.
bootstrap <- function(raw, low, draws=1000L, block=21L) {
  set.seed(6006, kind="Mersenne-Twister", normal.kind="Inversion", sample.kind="Rejection")
  n <- nrow(raw)
  theta4 <- c(45,51,low)*pi/45
  gap <- function(sample) {
    ab <- coeff(whiten(sample))
    u <- ab[2]
    v <- ab[3]
    c(setNames(u*(1-cos(theta4))-v*sin(theta4), c("fixed45","fixed51","heldMinimumAngle")),
      reselectMinimum = u+sqrt(u*u+v*v))
  }
  values <- replicate(draws, {
    starts <- sample.int(n-block+1, ceiling(n/block), replace=TRUE)
    idx <- as.vector(outer(seq_len(block)-1L, starts, "+"))[seq_len(n)]
    gap(raw[idx,])
  })
  stopifnot(min(values[4,]) >= -1e-12)
  rbind(observed=gap(raw), apply(values,1,quantile,c(.025,.975),type=7))
}
chart <- numbers(points_in(705))
close_enough(chart[,1], seq(0,90,5))
for (pair in list(c("Banks","Software"), c("Size","Value"))) {
  raw <- Y[,pair]
  z <- whiten(raw)
  close_enough(crossprod(z)/Tn, diag(2))
  ab <- coeff(z)
  amp <- sqrt(sum(ab[2:3]^2))
  high <- (atan2(ab[3],ab[2])*45/pi) %% 90
  low <- (high+45) %% 90
  scores <- vapply(0:90, function(a) sum(kurt(z %*% rotate(a))), numeric(1))
  close_enough(scores, ab[1] + ab[2]*cos((0:90)*pi/45) + ab[3]*sin((0:90)*pi/45))
  cat(paste(pair, collapse=" and "), "\n")
  print(c(correlation=cor(raw)[1,2], unwhitened=sum(kurt(raw)), zero=scores[1],
          equal=scores[46], at51=scores[52], highAngle=high, lowAngle=low,
          maximum=ab[1]+amp, minimum=ab[1]-amp))
  if (pair[1]=="Banks") {
    close_enough(scores[1+chart[,1]], chart[,2], .005)
    close_enough(c(cor(raw)[1,2], scores[7], scores[52]), c(-.14,11.52,9.64), .005)
  } else close_enough(ab[1]+c(-amp,amp), c(9.11,9.70), .005)
  print(bootstrap(raw, round(low)))
}

# Procedure 4.2, identity start, population normalization, no Kaiser scaling.
X <- scale(Y) * sqrt(Tn/(Tn-1))
s <- svd(X, nu=4, nv=4)
Z <- s$u * sqrt(Tn)
L <- s$v %*% diag(s$d[1:4]/sqrt(Tn))
rownames(L) <- nms
# Set the arbitrary PCA signs to match the first series in each printed group.
anchor <- c("Market Sensitivity","Software","Oil, Gas & Consumable Fuels","Banks")
orientation <- diag(sign(diag(L[anchor,])) * c(1,1,-1,1))
L <- L %*% orientation
Z <- Z %*% orientation
R <- diag(4)
for (i in seq_len(3000L)) {
  rotated <- Z %*% R
  G <- rotated^3 - rotated %*% diag(colMeans(rotated^2))
  step <- svd(crossprod(Z,G))
  R_new <- tcrossprod(step$u, step$v)
  delta <- max(abs(R_new-R))
  R <- R_new
  if (delta < 1e-10) break
}
stopifnot(delta < 1e-10)
Lr <- L %*% R
Zr <- Z %*% R
close_enough(crossprod(R), diag(4))
close_enough(tcrossprod(Z,L), tcrossprod(Zr,Lr))
share <- 100 * sum(s$d[1:4]^2) / sum(s$d^2)
results <- c(pct=share, before=sum(kurt(Z)), after=sum(kurt(Zr)))
close_enough(results, c(26.2,21.9,24.6), .05)
print(c(results, iterations=i))
tab <- fields(setdiff(726:744, c(730,735,740)))
for (j in 1:4) {
  rows <- 4*(j-1)+1:4
  for (side in 1:2) {
    values <- list(L,Lr)[[side]][,j]
    top <- head(values[order(-abs(values))], 4)
    labels <- sub("^Technology Hardware,.*", "Technology Hardware", names(top))
    labels <- sub("^Semiconductors &.*", "Semiconductors", labels)
    stopifnot(all(labels == tab[rows,2*side]))
    close_enough(top, numbers(tab[rows,2*side+1,drop=FALSE]), .005)
  }
}
print(c(before=L["Building Products",2], after=Lr["Building Products",2],
        absRank=unname(rank(-abs(Lr[,2]))["Building Products"])))
cat("Compared all 19 plotted points and both sets of 16 table entries.\n")
