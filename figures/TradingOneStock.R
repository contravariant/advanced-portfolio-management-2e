library(magrittr)
library(RColorBrewer)


plotter <- function(R, kappa=1, sigma=NA, rho=.1, liquidate=F){
  r <- diff(R)
  N_p <- length(R)
  if (is.na(sigma)){
    R_0 <- ifelse(liquidate, mean(R), R[N_p])
    x_dot <- (R_0 - R/kappa) %>% head(-1)
  } else {
    b <- sigma*sqrt(rho/kappa)
    f <- R/b
    index <- seq(1, N_p)
    int_1 <- cumsum(exp(-b*index)*f)
    int_2 <- cumsum(exp(b*index)*f)
    exp_1 <- exp(-b*index)
    exp_2 <- 1/exp_1
    if (liquidate){
      theta <- (-exp_2[N_p]/2 * int_1[N_p] + exp_1[N_p]/2 * int_2[N_p])/sinh(b*N_p)
    } else {
      theta <- sum(f*cosh(b*(index - N_p - 1)))/cosh(b*N_p)
    }
    x_dot <- (exp_2/2*(theta - int_1) + exp_1/2*(theta - int_2)) %>% head(-1)
  }
  x <- cumsum(x_dot)
  # browser()
  pnl <- x[-N_p]*r - 1/(2*kappa)*x_dot^2
  cumpnl <- cumsum(pnl)
  palette <- brewer.pal(6, 'Dark2')
  par(mfrow=c(3, 2), mar=c(1,4,2,2)+.2)
  plot(r, type='l', col=palette[1], ylab='Return'); grid()
  plot(R, type='l', col=palette[2], ylab='Cumulative Return'); grid()
  plot(x_dot, type='l', col=palette[3], ylab='Participation Rate'); grid()
  plot(x, type='l', col=palette[4], ylab='NVM'); grid()
  plot(pnl, type='l', col=palette[5], ylab='PnL'); grid()
  plot(cumpnl, type='l', col=palette[6], ylab='Cumulative PnL'); grid()
}

R_pulse  <- c(rep(0,100), (1:100)/100, (100:1)/100, rep(0,100))
R_sine <- sin(2*pi*(0:599)/599)
R_linear  <- c((400:1)/400,  rep(0,200)) %>% cumsum
R_const  <- c((400:1)/400,  rep(0,200))
R_exp  <- exp(-(1:800)/200) %>% cumsum

plotter(R_linear, sigma=.001, liquidate = T)

plotter(R_linear, liquidate = T)


pdf('~/Google Drive/Dropbox/latex/TradingOneStock_plot_lineardecay_liquidate.pdf', width=12,height = 8)
  plotter(R_linear, liquidate = T)
dev.off()
pdf('~/Google Drive/Dropbox/latex/TradingOneStock_plot_lineardecay_noliquidate.pdf', width=12,height = 8)
  plotter(R_linear, liquidate = F)
dev.off()

pdf('~/Google Drive/Dropbox/latex/TradingOneStock_plot_expdecay_liquidate.pdf', width=12,height = 8)
plotter(R_exp, liquidate = T)
dev.off()
pdf('~/Google Drive/Dropbox/latex/TradingOneStock_plot_expdecay_noliquidate.pdf', width=12,height = 8)
plotter(R_exp, liquidate = F)
dev.off()
pdf('~/Google Drive/Dropbox/latex/TradingOneStock_plot_pulse_liquidate.pdf', width=12,height = 8)
plotter(R_pulse, liquidate = T)
dev.off()
pdf('~/Google Drive/Dropbox/latex/TradingOneStock_plot_pulse_noliquidate.pdf', width=12,height = 8)
plotter(R_pulse, liquidate = F)
dev.off()
pdf('~/Google Drive/Dropbox/latex/TradingOneStock_plot_sine_liquidate.pdf', width=12,height = 8)
plotter(R_sine, liquidate = T)
dev.off()
pdf('~/Google Drive/Dropbox/latex/TradingOneStock_plot_sine_noliquidate.pdf', width=12,height = 8)
plotter(R_sine, liquidate = F)
dev.off()

pdf('~/Google Drive/Dropbox/latex/TradingOneStock_plot_const_liquidate.pdf', width=12,height = 8)
plotter(R_const, liquidate = T)
dev.off()
pdf('~/Google Drive/Dropbox/latex/TradingOneStock_plot_const_noliquidate.pdf', width=12,height = 8)
plotter(R_const, liquidate = F)
dev.off()

