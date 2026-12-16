# Rebuild the return-comparison plot and the estimates used in the chapter.
# Usage: Rscript figures/BAC_KO_AXUS4_regression.R returns.csv plot.pdf estimates.csv 'Benchmark name'
# The CSV must contain date (YYYY-MM-DD), market_pct, bac_pct, and ko_pct.
# Return columns are daily excess returns in percentage points (1.0 means 1%).

args <- commandArgs(trailingOnly = TRUE)
if (length(args) != 4L || !nzchar(trimws(args[4L]))) {
  stop("Usage: Rscript figures/BAC_KO_AXUS4_regression.R returns.csv plot.pdf estimates.csv 'Benchmark name'",
       call. = FALSE)
}

returns <- read.csv(args[1L], stringsAsFactors = FALSE)
return_columns <- c("market_pct", "bac_pct", "ko_pct")
required <- c("date", return_columns)
if (!all(required %in% names(returns))) {
  stop("Missing CSV columns: ", paste(setdiff(required, names(returns)), collapse = ", "),
       call. = FALSE)
}
dates <- as.Date(returns$date, format = "%Y-%m-%d")
if (anyNA(dates) || any(format(dates, "%Y-%m-%d") != returns$date)) {
  stop("Dates must be valid ISO dates in YYYY-MM-DD format.", call. = FALSE)
}
if (anyDuplicated(dates)) {
  stop("Each date must occur only once in the input CSV.", call. = FALSE)
}
if (!all(vapply(returns[return_columns], is.numeric, logical(1)))) {
  stop("The return columns must be numeric, with missing observations left blank or marked NA.",
       call. = FALSE)
}
returns$date <- dates
complete <- Reduce(`&`, lapply(returns[return_columns], is.finite))
if (any(!complete)) {
  message("Excluded ", sum(!complete), " date(s) with missing or non-finite returns.")
}
returns <- returns[complete, required]
returns <- returns[order(returns$date), ]

tickers <- c("BAC", "KO")
stock_columns <- c(BAC = "bac_pct", KO = "ko_pct")
annualization <- 252L
periods <- data.frame(
  period = c("2018-2019", as.character(2016:2020)),
  from = as.Date(c("2018-01-02", paste0(2016:2020, "-01-01"))),
  to = as.Date(c("2019-12-31", paste0(2016:2020, "-12-31")))
)

estimate_period <- function(period, from, to) {
  data <- returns[returns$date >= from & returns$date <= to, ]
  if (nrow(data) < 30L) {
    stop(period, " has only ", nrow(data), " complete market/BAC/KO dates (need at least 30).",
         call. = FALSE)
  }
  series_sd <- vapply(data[return_columns], sd, numeric(1))
  if (any(!is.finite(series_sd) | series_sd == 0)) {
    stop("Non-varying or invalid return series in ", period, ".", call. = FALSE)
  }

  fits <- lapply(stock_columns, function(column) {
    lm(reformulate("market_pct", response = column), data = data)
  })
  estimates <- lapply(tickers, function(ticker) {
    fit <- fits[[ticker]]
    coefficients <- coef(fit)
    intervals <- confint(fit, level = 0.95)
    data.frame(
      period = period,
      ticker = ticker,
      n = nobs(fit),
      start_date = min(data$date),
      end_date = max(data$date),
      annual_alpha_pct = unname(coefficients[1L] * annualization),
      annual_alpha_ci_low_pct = intervals[1L, 1L] * annualization,
      annual_alpha_ci_high_pct = intervals[1L, 2L] * annualization,
      beta = unname(coefficients[2L]),
      beta_ci_low = intervals[2L, 1L],
      beta_ci_high = intervals[2L, 2L],
      r_squared = summary(fit)$r.squared,
      market_daily_sd_pct = unname(series_sd["market_pct"]),
      residual_daily_sd_pct = sd(residuals(fit))
    )
  })
  list(data = data, fits = fits, estimates = do.call(rbind, estimates))
}

results <- Map(estimate_period, periods$period, periods$from, periods$to)
estimates <- do.call(rbind, lapply(results, `[[`, "estimates"))

draw_plot <- function(result, path, benchmark_name) {
  data <- result$data
  estimates <- result$estimates
  x_ticks <- pretty(data$market_pct, n = 6L)
  y_ticks <- pretty(unlist(data[stock_columns], use.names = FALSE), n = 6L)
  pdf(path, width = 7.1, height = 3.45, family = "Helvetica", useDingbats = FALSE)
  on.exit(dev.off())
  par(mfrow = c(1, 2), oma = c(1.9, 2.05, 0.25, 0.4),
      mar = c(1.75, 2.35, 2.55, 0.6), mgp = c(1.6, 0.4, 0),
      tcl = -0.22, las = 1, xaxs = "i", yaxs = "i")

  titles <- c(BAC = "Bank of America (BAC)", KO = "Coca-Cola (KO)")
  for (ticker in tickers) {
    row <- estimates[estimates$ticker == ticker, ]
    plot(data$market_pct, data[[stock_columns[[ticker]]]], type = "n",
         xlim = range(x_ticks), ylim = range(y_ticks), xlab = "", ylab = "", axes = FALSE)
    abline(h = 0, v = 0, col = "grey82", lwd = 0.6)
    points(data$market_pct, data[[stock_columns[[ticker]]]],
           pch = 16, cex = 0.4, col = "blue")
    abline(result$fits[[ticker]], col = "black", lwd = 1.4)
    axis(1, at = x_ticks, cex.axis = 0.83, lwd = 0.55, col = "grey50")
    axis(2, at = y_ticks, cex.axis = 0.83, lwd = 0.55, col = "grey50")
    box(col = "grey50", lwd = 0.55)
    mtext(titles[[ticker]], side = 3, line = 1.32, font = 2, cex = 0.94)
    fit_label <- bquote(beta == .(sprintf("%.2f", row$beta)) ~ "  " ~
                          R^2 == .(sprintf("%.2f", row$r_squared)))
    mtext(fit_label, side = 3, line = 0.26, cex = 0.78, col = "grey26")
  }

  mtext(paste0(benchmark_name, " daily excess return (%)"), side = 1,
        outer = TRUE, line = 0.48, cex = 0.93)
  mtext("Stock daily excess return (%)", side = 2, outer = TRUE, line = 0.4, las = 0, cex = 0.93)
}

draw_plot(results[[1L]], args[2L], trimws(args[4L]))
write.csv(estimates, args[3L], row.names = FALSE)
