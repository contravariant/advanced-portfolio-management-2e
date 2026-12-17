# Mathematical checks for multifactor-v0, chapter_factorintro_wiley.tex.
# From the book root, Rscript --vanilla editorial/multifactor/notes/t01-critic-math-codex-check.R
# Base R only. Reads existing data, prints to stdout, creates no files.
# Unit inputs and small matrices below are algebraic tests, not empirical observations.
options(digits = 10, width = 110)
same <- function(x, y, tol = 1e-10) {
  stopifnot(identical(dim(x), dim(y)), length(x) == length(y),
            all(is.finite(x)), all(is.finite(y)),
            max(abs(x - y)) <= tol * max(1, abs(y)))
}
section <- function(s) cat("\n", s, "\n", sep = "")
quad <- function(w, A) drop(crossprod(w, A %*% w))
ratio <- function(x) mean(abs(x)) / sd(x)
Q <- function(t) matrix(c(cos(t), sin(t), -sin(t), cos(t)), 2)

section("4.1 / L48-58   Loading signs and storage")
# A sign change on a factor must be paired with the same change on its loading.
flip <- diag(c(1, -1))
same(flip %*% flip, diag(2))
# The absolute scale of a cash-flow yield changes when price alone changes.
same((1/0.5)/(1/1), 2)
n <- 5000
m <- 50
packed <- function(k) k * (k + 1) / 2
parts <- c(loadings = n*m, factor_cov = packed(m), specific_vars = n)
full <- packed(n)
print(parts)
print(c(distinct = full, approximation = n^2/2, MB_float32 = 4*full/1e6,
        MB_float64 = 8*full/1e6, model = sum(parts), MB_model32 = 4*sum(parts)/1e6,
        ratio = full/sum(parts), leading_ratio = (n^2/2)/(n*m)))
same(c(full, sum(parts), 4*full/1e6, (n^2/2)/(n*m)), c(12502500, 256275, 50.01, 50))
# No codec, physical transfer rate or dated market census is assumed.

section("4.1 and 4.2 / L64,94   Variance explained and change of coordinates")
# At the identity covariance the top m of n components explain only m/n.
same(sum(rep(1, m))/sum(rep(1, n)), 0.01)
book <- read.csv("output/BAC_KO_AXUS4_daily_returns.csv", stringsAsFactors = FALSE)
book$date <- as.Date(book$date)
yr <- format(book$date, "%Y")
stopifnot(!anyNA(book$date), !anyDuplicated(book$date), !is.unsorted(book$date),
          all(is.finite(as.matrix(book[c("market_pct", "bac_pct", "ko_pct")]))),
          nrow(book) == 1259, identical(unique(yr), as.character(2016:2020)))
pair <- book[yr %in% c("2018", "2019"), ]
x <- pair$market_pct
y <- pair$bac_pct
raw <- lm(y ~ x)
centered <- lm(y ~ I(x - mean(x)))
response_centered <- lm(I(y - mean(y)) ~ x)
zfit <- lm(y ~ scale(x))
same(fitted(raw), fitted(centered))
same(fitted(response_centered), fitted(raw) - mean(y))
same(residuals(response_centered), residuals(raw))
same(coef(response_centered), coef(raw) - c(mean(y), 0))
same(summary(response_centered)$r.squared, summary(raw)$r.squared)
same(fitted(raw), fitted(zfit))
same(coef(centered), c(coef(raw)[1] + mean(x)*coef(raw)[2], coef(raw)[2]))
same(coef(zfit), c(mean(y), sd(x)*coef(raw)[2]))
same(c(mean(as.numeric(scale(x))), sd(as.numeric(scale(x)))), c(0, 1))
fit_stats <- function(fit) c(unname(coef(fit)), summary(fit)$r.squared)
cmp <- t(vapply(list(raw = raw, centered = centered, zscored = zfit), fit_stats, numeric(3)))
colnames(cmp) <- c("intercept_pct", "slope", "R2")
print(cmp)
same(cmp[, 3], rep(cmp[1, 3], 3))
stopifnot(length(x) == 503)
# Without a constant, centering a nonzero-mean predictor can change its span.
u <- 1:3
same(lm.fit(cbind(u), u)$fitted.values, as.numeric(u))
same(lm.fit(cbind(u - mean(u)), u)$fitted.values, u - mean(u))
# Date-dependent sign changes preserve each fit, yet pooling the new coordinates
# changes the off-diagonal covariance. The final date uses the original basis.
Z <- cbind(c(1, 1, -1, -1), c(2, 1, -2, -1))
signs <- c(-1, 1, -1, 1)
Zstar <- Z * cbind(1, signs)
same(Zstar * cbind(1, signs), Z)
same(c(cov(Z)[1,2], cov(Zstar)[1,2]), c(2, -2/3))
print(c(original_cov = cov(Z)[1,2], mixed_dates_cov = cov(Zstar)[1,2]))
same(c(var(rowSums(Z)), var(rowSums(Zstar))), c(26/3, 10/3))
print(c(original_sum_variance = var(rowSums(Z)), mixed_dates_sum_variance = var(rowSums(Zstar))))

section("4.2 / L96-101   Annual dollar risk and horizon conversion")
gmv <- 1e9
same(0.10 * gmv, 100e6)
print(c(dollars = 0.10 * gmv, given_dollar_example = 10e6))
same(sd(2*y), 2*sd(y))
k <- c(weeks = 52, days = 252, months = 12, quarters = 4)
print(rbind(multiplier = sqrt(k), period_pct_if_annual_10pct = 10/sqrt(k)))
same((10/sqrt(k))^2*k, rep(100, length(k)))
print(table(yr))
same(mean(as.numeric(table(yr))), 251.8)
# Two independent fair +/-1% simple returns compound with an extra variance term.
paths <- expand.grid(x = c(-1,1)/100, y = c(-1,1)/100)
pvar <- function(a) mean((a - mean(a))^2)
same(with(paths, pvar(x+y)), 2*0.01^2)
same(with(paths, pvar((1+x)*(1+y)-1)), 2*0.01^2 + 0.01^4)

section("4.2 / L104-109   Absolute returns versus standard deviation")
normal <- 2 * integrate(function(z) z*dnorm(z), 0, Inf, rel.tol = 1e-12)$value
same(normal, sqrt(2/pi))
same(round(normal, 1), 0.8)
# Symmetric sign times a Pareto magnitude with tail probability x^(-a), x >= 1.
# For a=17/4 the fourth moment is finite and kurtosis exceeds three.
a <- 17/4
mom <- function(p) integrate(function(x) a*x^(p-a-1), 1, Inf, rel.tol = 1e-10)$value
pareto <- mom(1)/sqrt(mom(2))
kurt <- mom(4)/mom(2)^2
same(c(pareto, kurt), c(3*sqrt(17)/13, 81/17))
stopifnot(pareto > 0.8, kurt > 3)
print(c(normal = normal, Pareto = pareto, Pareto_kurtosis = kurt))
# Chapter 3 conventions. One intercept and beta per stock per sample, returns in percentage points.
specific_stats <- function(df) {
  r <- as.matrix(df[c("bac_pct","ko_pct")])
  fit <- lm(r ~ df$market_pct)
  e <- residuals(fit)
  sp <- r - outer(df$market_pct, coef(fit)[2, ])
  same(sp, sweep(e, 2, coef(fit)[1, ], "+"))
  c(N = nrow(df), market = ratio(df$market_pct), BAC_specific = ratio(sp[,1]),
    KO_specific = ratio(sp[,2]), BAC_resid = ratio(e[,1]), KO_resid = ratio(e[,2]),
    rho = cor(e[,1],e[,2]))
}
diagnostics <- rbind(pooled = specific_stats(book), t(vapply(split(book, yr), specific_stats, numeric(7))))
print(diagnostics)
same(round(diagnostics[c("2019","2020"), "rho"], 3), c(-0.177, 0.223))
stopifnot(all(diagnostics["pooled", 2:6] < 0.8))

section("4.2 / L111-116   Fixed-year sampling and coverage")
sessions <- 252
hours <- 6.5
counts <- sessions * c(daily = 1, hour_equivalents = hours, ten_min = hours*60/10)
print(counts)
same(counts, c(252, 1638, 9828))
same(c(round(counts[2],-1), round(counts[3],-2)), c(1640,9800))
# Annual sigma normalized to one. A relative SNR of one here means unchanged.
K <- c(252, 1640, 9800, 1638, 9828)
se <- sqrt(K * (1/K) / K^2)
same(se, (1/sqrt(K))/sqrt(K))
same(K*se, rep(1,length(K)))
print(data.frame(K, se, annual_se = K*se, relative_SNR = (1/K)/se))
z <- qnorm(0.975)
same(round(z,2), 1.96)
coverage <- 2*pnorm(1.96)-1
same(round(coverage, 4), 0.95)
# On the scale of the true interval mean, its distance to the printed center is zero.
truth_coverage <- as.numeric(all(0 <= 1.96*se))
print(c(z = z, coverage_rounded_z = coverage, coverage_if_centered_on_truth = truth_coverage))
# A longer span T years does reduce the s.e. of the annualized drift.
Tyears <- length(unique(yr))
same(sqrt(Tyears*K*(1/K))/Tyears, rep(1/sqrt(Tyears),length(K)))

section("4.2 / L118-124   Risk budget and beta")
# Normalize both risk budget and comparison volatility to one.
print(c(scale_if_forecast_half = 1/0.5, scale_if_forecast_twice = 1/2,
        variance_shock_left_after_6_months_at_3_month_half_life = 2^(-6/3)))
same(c(1/0.5, 1/2, 2^(-6/3)), c(2, 0.5, 0.25))
# Two stocks with a unit market loading, unit factor variance and specific SDs 1,2.
v <- c(0.5, 0.5)
w <- c(1, 0)
common <- matrix(1, 2, 2)
S <- common + diag(c(1,4))
beta <- function(w,v,S) drop(crossprod(w, S %*% v))/quad(v,S)
same(c(beta(v,v,S), beta(w,v,common), beta(w,v,S)), c(1,1,2/3))
print(c(self_beta = beta(v,v,S), common_only = beta(w,v,common), full = beta(w,v,S)))
# Regressing the components on their own benchmark gives exactly offsetting residuals.
slopes <- drop(S %*% v)/quad(v,S)
P <- diag(2) - outer(slopes,v)
same(drop(v %*% P), c(0,0))
same(quad(v, P %*% S %*% t(P)), 0)
stopifnot(all(diag(P %*% S %*% t(P)) > 0))

section("4.2 / L126-137   Table 3.7 and limits of diversification")
N <- c(1,10,100,1000)
resvol <- vapply(N, function(j) sqrt(sum(rep((100e6/j*0.01)^2, j))), 0.0)
mktvol <- vapply(N, function(j) sum(rep(100e6/j, j))*0.01, 0.0)
share <- 100*resvol^2/(resvol^2+mktvol^2)
print(data.frame(N, resvol, mktvol, pct = share))
same(signif(resvol,3), c(1e6,316e3,100e3,31.6e3))
same(mktvol, rep(1e6,4))
same(share, 100/(1+N))
same(round(share,2), c(50,9.09,0.99,0.10))
specific <- diag(c(1,4))
same(quad(v,specific), 5/4)
same(max(diag(specific))*sum(v^2), 2)
same(quad(c(0.8,0.2),specific), 0.8)
same(quad(v, matrix(1,2,2)), 1)
conc <- c(1/2, rep(1/(2*49),49))
same(c(sum(conc),sum(conc^2)), c(1,25/98))
print(c(equal_50_sd = 1/sqrt(50), concentrated_50_sd = sqrt(sum(conc^2)),
        effective_equal_vol_names = 1/sum(conc^2), unequal_vol_sd = sqrt(5/4),
        unequal_vol_bound = sqrt(2)))

section("4.3 / L144   Shock size and volatility persistence")
# A stationary symmetric two-state chain stays in its current state with
# probability p. Returns have equiprobable signs and magnitudes 1 or H.
p <- 0.99
for (H in c(2,100)) {
  mag <- c(1,H)
  transition <- matrix(c(p,1-p,1-p,p),2)
  d <- mag - mean(mag)
  same(quad(d,transition)/sum(d^2), 2*p-1)
}
print(c(absolute_return_lag1 = 2*p-1))

section("4.3 / Fig. 4.2 and L196-200   Identification, residuals and mimicking portfolios")
# A country column and both industry flags are linearly dependent.
D <- cbind(1, c(1,1,0), c(0,0,1))
stopifnot(qr(D)$rank == 2)
same(drop(D %*% c(1,-1,-1)), rep(0,3))
# For an identified system, compare OLS to a nonconstant positive weight matrix.
B <- cbind(1, u)
f <- c(1,2)
alpha <- c(2,0,0)
eps <- c(0,0,1)
r <- alpha + drop(B %*% f) + eps
for (W in list(diag(3), diag(1:3))) {
  Vt <- solve(crossprod(B, W %*% B), crossprod(B,W))
  M <- diag(3) - B %*% Vt
  adj <- drop(Vt %*% (r - alpha))
  raw_fmp <- drop(Vt %*% r)
  ehat <- drop(M %*% (r - alpha))
  same(Vt %*% B, diag(2))
  same(adj, f + drop(Vt %*% eps))
  same(raw_fmp - adj, drop(Vt %*% alpha))
  same(ehat, drop(M %*% eps))
  same(drop(crossprod(B, W %*% ehat)), c(0,0))
  same(drop(B %*% adj) + ehat, r - alpha)
  # With W = inverse specific covariance, the noise covariance is (B' W B)^(-1).
  Omega_e <- solve(W)
  same(Vt %*% Omega_e %*% t(Vt), solve(crossprod(B, W %*% B)))
  same(Vt %*% Omega_e %*% t(M), matrix(0, 2, 3))
  # Z-scoring the second loading preserves the fit if we retain the first column.
  C <- matrix(c(1,0,mean(u),sd(u)),2)
  Bnew <- B %*% solve(C)
  same(Bnew, cbind(1, (u - mean(u))/sd(u)))
  Vnew <- solve(crossprod(Bnew,W %*% Bnew), crossprod(Bnew,W))
  same(Vnew, C %*% Vt)
  same(Bnew %*% Vnew, B %*% Vt)
  print(rbind(latent = f, adjusted = adj, raw_FMP = raw_fmp))
  if (all(W == diag(3))) {
    same(Vt[2, ], c(-0.5,0,0.5))
    same(c(f[2], adj[2], raw_fmp[2]), c(2,2.5,1.5))
    same(diag(M %*% Omega_e %*% t(M)), c(1,4,1)/6)
    print(M %*% Omega_e %*% t(M))
  } else {
    same(adj[2], 2.6)
    # OLS with the same nonconstant specific variances need not have zero cross-covariance.
    ols <- solve(crossprod(B), t(B))
    stopifnot(max(abs(ols %*% Omega_e %*% t(diag(3) - B %*% ols))) > 0)
  }
}
# A realized positive factor need not have a positive mean.
same(mean(c(-1,1)), 0)
# Identical risk inputs, distinct means from changing alpha.
stopifnot(any(alpha != 0))
same(cov(cbind(x,y)), cov(sweep(cbind(x,y), 2, alpha[1:2], "+")))

section("Additional source check for Fig. 4.1 and L94,109,119   Candidate data")
# The brief's literal EQI Wiley/factordata.csv was not found. This sibling folder
# matches the layout used by figures/factorplots.R. No vendor data are copied.
folder <- "../../factordata"
paths <- file.path(folder, sprintf("factor_returns_%d.csv", 1998:2020))
if (!all(file.exists(paths))) {
  cat("SKIPPED sibling series. Core chapter checks completed.\n")
} else {
  dat <- do.call(rbind, lapply(paths, read.csv, stringsAsFactors = FALSE))
  stopifnot(identical(names(dat), c("FactorName","Return","date")),
            !anyNA(dat), all(is.finite(dat$Return)), !anyDuplicated(dat[c("FactorName","date")]),
            all(table(dat$date) == 82), length(unique(dat$FactorName)) == 82)
  series <- xtabs(Return ~ date + FactorName, dat)
  dates <- as.Date(rownames(series))
  stopifnot(!anyNA(dates), !is.unsorted(dates), nrow(series) == 5699)
  print(range(dates))
  print(dim(series))
  ix <- match(book$date, dates)
  matched <- !is.na(ix)
  stopifnot(sum(matched) == 1170, all(matched == (book$date <= max(dates))))
  dif <- series[ix[matched],"Market Intercept"] - book$market_pct[matched]
  same(max(abs(dif)), 0)
  print(c(market_dates = sum(matched), max_abs_difference = max(abs(dif))))
  print(range(apply(series, 2, ratio)))
  # Calendar-month SD of the daily market series, in percentage points.
  market_sd <- tapply(series[,"Market Intercept"], format(dates, "%Y-%m"), sd)
  full_months <- market_sd[names(market_sd) < "2020-08"]
  print(c(full_months[c("2008-09","2016-11","2020-03")], median = median(full_months)))
  # Use both columns named in Fig. 4.1 to test the two symbolic stock equations.
  # These time-series fits are diagnostics. The figure supplies no parameter values.
  cols <- c("Market Intercept","Value")
  F <- series[,cols]
  idx <- match(pair$date, dates)
  X <- F[idx,,drop = FALSE]
  Y <- as.matrix(pair[c("bac_pct","ko_pct")])
  joint <- lm.fit(cbind(1,X),Y)
  stopifnot(joint$rank == 3)
  A <- joint$coefficients[1,]
  L <- t(joint$coefficients[-1,,drop = FALSE])
  E <- joint$residuals
  same(sweep(X %*% t(L), 2, A, "+") + E, Y)
  same(crossprod(X, E), matrix(0,2,2), tol = 1e-8)
  same(cov(Y), L %*% cov(X) %*% t(L) + cov(E))
  same(drop(cov(X[,1],Y)), L[,1]*var(X[,1]) + L[,2]*cov(X[,1],X[,2]))
  same(coef(raw)[2], L[1,1] + L[1,2]*cov(X[,1],X[,2])/var(X[,1]))
  same((X %*% flip) %*% t(L %*% flip), X %*% t(L))
  print(L)
  # For date rows F, F* = F Q, B* = B Q, Omega* = Q' Omega Q.
  R <- Q(pi/4)
  Fnew <- F %*% R
  Lnew <- L %*% R
  same(Fnew %*% t(Lnew), F %*% t(L))
  # Check how the two BAC contributions change at the first in-sample date.
  pieces <- rbind(original = as.numeric(F[idx[1], ]) * L[1, ],
                  rotated = as.numeric(Fnew[idx[1], ]) * Lnew[1, ])
  colnames(pieces) <- c("first", "second")
  same(sum(pieces[1, ]), sum(pieces[2, ]))
  stopifnot(all(abs(pieces[1, ] - pieces[2, ]) > 1e-6))
  cat("BAC contributions in percentage points on", as.character(pair$date[1]), "\n")
  print(cbind(pieces, total = rowSums(pieces)))
  same(Lnew %*% cov(Fnew) %*% t(Lnew), L %*% cov(F) %*% t(L))
  same(drop(crossprod(Lnew,v)), drop(t(R) %*% crossprod(L,v)))
  stopifnot(max(abs(Fnew %*% t(Lnew) - F %*% t(L))) < 1e-13,
            max(abs(Lnew %*% cov(Fnew) %*% t(Lnew) - L %*% cov(F) %*% t(L))) < 1e-13)
  print(c(max_common_return_change = max(abs(Fnew %*% t(Lnew) - F %*% t(L))),
          max_common_cov_change = max(abs(Lnew %*% cov(Fnew) %*% t(Lnew) - L %*% cov(F) %*% t(L)))))
  # Rohe-Zeng (arXiv 2004.05387v2), eq. (1), evaluated on sqrt(T)*U.
  # U = left singular vectors of the centered two-column matrix. No row normalization.
  # Descriptive change of fourth moments only. No latent-factor identification assumed.
  Fc <- scale(F, center = TRUE, scale = FALSE)
  Z <- sqrt(nrow(Fc)) * svd(Fc, nu = 2, nv = 0)$u
  same(crossprod(Z)/nrow(Z), diag(2))
  score <- function(theta) {
    rotated <- Z %*% Q(theta)
    sum(colMeans(rotated^4) - colMeans(rotated^2)^2)
  }
  # The two-column criterion is a quartic with period pi/2. Thus its only
  # harmonics are the constant and the sine and cosine at 4 theta.
  base <- (score(0) + score(pi/4))/2
  cc <- score(0) - base
  ss <- score(pi/8) - base
  angle <- atan2(ss,cc)/4
  same(score(angle), base + sqrt(cc^2 + ss^2))
  stopifnot(score(angle) > score(0), score(angle) > score(pi/4))
  print(c(unrotated = score(0), rotated_45 = score(pi/4), maximum = score(angle)))
  cat("All core checks and additional sibling-series diagnostics completed.\n")
}
