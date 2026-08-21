library(tidyverse) 
library(magrittr)
library(zeallot)
library(lubridate) 
library(glue)
library(data.table)
library(tidyr)
library(xtable)
library(forcats)
library(roll)
 
#---- data ----
sectorindustries <- list(
  # energy includes utilities
  energy=c('Oil, Gas & Consumable Fuels','Electrical Equipment','Electronic Equipment, Instruments & Components', 
           'Gas Utilities','Electric Utilities','Energy Equipment & Services',
           'Independent Power and Renewable Electricity Producers','Multi-Utilities','Water Utilities'),
  # industrials includes materials
  industrials=c('Chemicals','Paper & Forest Products','Metals & Mining',
                'Air Freight & Logistics','Airlines',
                'Building Products','Commercial Services & Supplies','Communications Equipment',
                'Construction & Engineering','Construction Materials','Containers & Packaging',
                'Industrial Conglomerates', 'Machinery','Marine',
                'Professional Services','Road & Rail',
                'Trading Companies & Distributors',
                'Transportation Infrastructure'),
  # financials includes real estate
  financials=c('Banks','Capital Markets','Consumer Finance','Equity Real Estate Investment Trusts (REITs)',
               'Insurance','Mortgage Real Estate Investment Trusts (REITs)',
               'Real Estate Management & Development','Diversified Financial Services','Thrifts & Mortgage Finance'),
  # consumer staples and durables
  consumer=c('Auto Components','Automobiles','Beverages','Distributors','Diversified Consumer Services','Food & Staples Retailing',
             'Food Products','Hotels, Restaurants & Leisure', 'Internet & Direct Marketing Retail',
             'Multiline Retail','Tobacco', 'Textiles, Apparel & Luxury Goods','Specialty Retail',
             'Household Durables','Leisure Products','Personal Products','Household Products'),
  # IT and comm services
  TMT=c('Diversified Telecommunication Services','IT Services',
        'Internet Software & Services','Media',
        'Semiconductors & Semiconductor Equipment',
        'Software','Technology Hardware, Storage & Peripherals','Wireless Telecommunication Services'),
  healthcare=c('Biotechnology',
               'Health Care Equipment & Supplies','Health Care Providers & Services',
               'Health Care Technology',
               'Life Sciences Tools & Services',
               'Pharmaceuticals'))
sectorindustries <- names(sectorindustries) %>% map(~ data.table(sector=.x, industry=sectorindustries[[.x]])) %>% rbindlist
dates <- seq(from=as.Date('1998-01-01'), to=as.Date('2018-01-01'), by=1)
width <- 365.25/4
dir_data <- '~/Google Drive/Dropbox/latex/APC_wiley/figures/assetdata/'
dir_figures <- '~/Google Drive/Dropbox/latex/APC_wiley/figures'

#---- functions ----
alpha_gen <- function(rets, ic, n_assets=100, equalsized_flag=FALSE, size_based=TRUE){
  # size-based is not used in the simulations
  n <- length(rets)
  n_assets <- ifelse(is.na(n_assets), n, min(n_assets, n)) 
  alpha <- rets*0 
  ind <- sample(1:n, n_assets) 
  rets_norm <- sqrt(sum(rets[ind]^2)) 
  if (size_based){ 
    alpha[ind] <- ic*rets[ind]/rets_norm + sqrt(1 - ic^2)*rnorm(n_assets)/sqrt(n_assets)  
  } else {
    alpha[ind] <- ic*sign(rets[ind])/rets_norm + sqrt(1 - ic^2)*rnorm(n_assets)/sqrt(n_assets)  
  }
  if (equalsized_flag) alpha[ind] <- sign(alpha[ind])
  alpha/sqrt(sum(alpha^2))
}


alpha_estimate <- function(x, x_min, tail=c('right', 'left')){
  tail <- match.arg(tail)
  if (tail=='left') x <- -x
  x_pos <- x[x > x_min]/x_min
  n <- length(x_pos)
  out <- 1+n/sum(log(x_pos))
  ifelse(n > 1, out, NA_real_)
}

sharpe_calc <- function(x, period=252) {
  mean(x, na.rm=TRUE)/sd(x, na.rm=TRUE)*sqrt(period)
}

# standard deviation of standard deviation
sdsd <- function(x, frac=.5){
  n <- length(x)
  m <- floor(n * frac)
  seq(1000) %>%
    map_dbl(~ sd(sample(x, replace = FALSE, m))) %>%
    sd %>%
    {. * sqrt(frac)}
}
  

norm_calc <- function(x,n) (sum(abs(x)^n))^(1/n)

risk_parity_calc <- function(w,vol, normalize=c('gmv','vol')){
  normalize <- match.arg(normalize)
  y <- w/vol 
  if (normalize=='gmv'){
    y <- y/norm_calc(y, 1)
  } else {
    y <- y/norm_calc(y*vol, 2) 
  }
  y
}
mean_variance_calc <- function(w, vol, vol_sector, p=1, 
                               normalize=c('gmv','vol')){
  normalize <- match.arg(normalize)
  y <- w/((1-p)*vol^2+p*vol_sector^2) 
  if (normalize=='gmv'){
    y <- y/norm_calc(y, 1)
  } else {
    y <- y/norm_calc(y*vol, 2) 
  }
  y
}


#--- execution ----
# PREPARES DATA
RETS <- dir(dir_data, full.names = TRUE)  %>%
  map( ~ {
    fname <- .x
    cat('reading', fname,'\n')
    tmp <- fread(fname)
    sectorclassification <- tmp[, c('AxiomaID', 'date', sectorindustries$industry), with=FALSE]
    sectorclassification <- sectorclassification[
      , lapply(.SD, sum)
      , by=AxiomaID
      , .SDcols=sectorindustries$industry
      ]
    sectorclassification <- data.table::melt(sectorclassification, id.vars='AxiomaID')[
      , .(industry=variable[value==max(value)][1]), by=AxiomaID]
    sectorclassification <- merge(sectorclassification, 
                                  sectorindustries, by='industry', all.x=TRUE)[
                                    , .(AxiomaID, sector)
                                    ]
    tmp <- tmp[`Estimation Universe`=='*'
               ][
                     , `:=`(
                       date=as.Date(date),
                       spec_ret=`Specific Return`, 
                         spec_risk=`Specific Risk`/100/sqrt(252),  
                         ADV=`20-Day ADV`/1e6) 
                     ][
                       ADV > 2
                       ] 
    tmp <- merge(tmp, sectorclassification, by='AxiomaID', all.x=TRUE)[
      , .(date, AxiomaID, spec_risk, ADV, spec_ret, sector)]  
    tmp
  }) %>%
  rbindlist
RETS <- RETS[ date <  '2020-01-01' ] 
 
set.seed(3141592)
#---- sharpe simulation ----
# the results are independent of ic value
par_list <- as.data.table(
  expand.grid(ic=c(0.05), 
              width=c(365.25/4, 365.25/12),
              n_assets=c(50,100,200), 
              equalsized_flag=c(TRUE, FALSE), 
              n_simulations=1:50)) %>%
  split(., 1:nrow(.))

SR_sim <- par_list %>% 
  map( ~{ 
    ic <- .x$ic
    width <- .x$width
    n_assets <- .x$n_assets 
    equalsized_flag <- .x$equalsized_flag 
    simulation <- .x$n_simulations
    cat(.x$n_simulations,'\n')
    all_dates <- sort(unique(RETS$date))
    rebalance_dates <- all_dates[seq(from=1, to=length(all_dates), by=width)]
    RETS_tmp <- copy(RETS)[order(date)][, rebal_cycle := floor(as.numeric(date - min(date))/width)+1]
    RETS_alpha <- RETS_tmp[
      , .(cum_ret = sum(spec_ret))
      , by=.(AxiomaID, sector, rebal_cycle)
      ][
        , `:=`(alpha = alpha_gen(cum_ret, 
                                 ic*width/30, 
                                 n_assets, 
                                 equalsized_flag=equalsized_flag),
               n_assets=.N)
        , by=.(rebal_cycle, sector)
        ][, cum_ret:=NULL]
    RETS_tmp <- merge(
      RETS_tmp
      , RETS_alpha, by=c('AxiomaID', 'rebal_cycle', 'sector')
      , all.x=TRUE)
    RETS_tmp <- RETS_tmp[  
      , `:=`(nmv_eqgmv = alpha/sum(abs(alpha)))
      , by=.(sector, date)
      ][  
        , `:=`(nmv_eqvol = nmv_eqgmv/sqrt(sum((nmv_eqgmv*spec_risk)^2)))
        , by=.(sector, date)
        ]
    PnL <- RETS_tmp[
      , .(pnl_eqgmv=sum(spec_ret*nmv_eqgmv), 
          pnl_eqvol=sum(spec_ret*nmv_eqvol),
          gmv_eqgmv=sum(abs(nmv_eqgmv)),
          gmv_eqvol=sum(abs(nmv_eqvol))
          )
      , by=.(sector, date)
    ]
    browser()
    performance <- PnL[, .(ret_eqgmv=mean(pnl_eqgmv)/mean(gmv_eqgmv), 
                           ret_eqvol=mean(pnl_eqvol)/mean(gmv_eqvol), 
                           sharpe_eqgmv=sharpe_calc(pnl_eqgmv), 
                           sharpe_eqvol=sharpe_calc(pnl_eqvol))
                   , by=sector
                   ][
                     , ':='(run=simulation, ic=ic, horizon=width,n_assets=n_assets,equalsized_flag=equalsized_flag)
                     ]
    performance
  }) %>%
  rbindlist 

# compute average sharpe and returns
SR_summary <- SR_sim[
  , .(
    `Sharpe_GMV`=mean(sharpe_eqgmv)
    , `Sharpe_volatility`=mean(sharpe_eqvol)
    , `ret_GMV`=mean(ret_eqgmv)
    , `ret_volatility`=mean(ret_eqvol)
    )
  , by=.(sector, horizon, 
         n_assets, ic, equalsized_flag)
  ][
    , `:=`(horizon=ifelse(round(horizon)==30,'monthly','quarterly'), 
           `alpha type`=ifelse(equalsized_flag, 'buy/sell', 'gaussian'))
    ] 
SR_summary <- melt(SR_summary, 
                   id.vars = c('sector', 'horizon', 'ic','n_assets', 
                               'equalsized_flag', 'alpha type'),
                   variable.name = 'metric',
                   value.name = 'value'
                   )
stop('simulations completed')

# sharpe ratio comparison, gaussian signal
pdf(file.path(dir_figures, 'sharpe_vol_timing_gaussian_ic0_05.pdf'), 
    width=12, height=6)
p <- SR_summary[`alpha type`=='gaussian' & 
                  ic==max(ic) & 
                  grepl('Sharpe_', metric)
                ][
                  , target:=sub('Sharpe_','', metric)
                  ] %>%
  ggplot(aes(x=sector, y=value, shape=target, 
             group=target, color=target)) +
  facet_grid(horizon ~ n_assets) +
  geom_point(size=2) +  
  geom_line(size=.5) + 
  ylab('sharpe') +
  theme_bw() +
  theme(legend.position="bottom")
print(p)
dev.off()
# sharpe ratio comparison, buy/sell signal
pdf(file.path(dir_figures, 'sharpe_vol_timing_signed_ic0_05.pdf'), 
    width=12, height=6)
p <- SR_summary[`alpha type`!='gaussian' & 
                  ic==max(ic) & 
                  grepl('Sharpe_', metric)
                ][
                  , target:=sub('Sharpe_','', metric)
                  ] %>%
  ggplot(aes(x=sector, y=value, shape=target, 
             group=target, color=target)) +
  facet_grid(horizon ~ n_assets) +
  geom_point(size=2) +  
  geom_line(size=.5) + 
  ylab('sharpe') +
  theme_bw() +
  theme(legend.position="bottom")
print(p)
dev.off() 
# return ratio comparison, gaussian signal
pdf(file.path(dir_figures, 'sharpe_vol_timing_gaussian_ic0_05.pdf'), 
    width=12, height=8)
p <- SR_summary[`alpha type`=='gaussian' & 
                  ic==max(ic) & 
                  grepl('ret_', metric)
                ][
                  , target:=sub('ret_','', metric)
                  ] %>%
  ggplot(aes(x=sector, y=value, shape=target, 
             group=target, color=target)) +
  facet_grid(horizon ~ n_assets) +
  geom_point(size=2) +  
  geom_line(size=.5) + 
  ylab('return') +
  theme_bw() +
  theme(legend.position="bottom")
print(p)
dev.off()
# return ratio comparison, buy/sell signal
pdf(file.path(dir_figures, 'return_vol_timing_signed_ic0_05.pdf'), 
    width=12, height=8)
p <- SR_summary[`alpha type`!='gaussian' & 
                  ic==max(ic) & 
                  grepl('Sharpe_', metric)
                ][
                  , target:=sub('Sharpe_','', metric)
                  ] %>%
  ggplot(aes(x=sector, y=value, shape=target, 
             group=target, color=target)) +
  facet_grid(horizon ~ n_assets) +
  geom_point(size=2) +  
  geom_line(size=.5) + 
  ylab('sharpe') +
  theme_bw() +
  theme(legend.position="bottom")
print(p)
dev.off() 
# return ratio comparison, buy/sell signal
pdf(file.path(dir_figures, 'return_vol_timing_signed_ic0_05.pdf'), 
    width=12, height=8)
p <- SR_summary[`alpha type`!='gaussian' & 
                  ic==max(ic) & 
                  grepl('ret_', metric)
                ][
                  , target:=sub('ret_','', metric)
                  ] %>%
  ggplot(aes(x=sector, y=value, shape=target, 
             group=target, color=target)) +
  facet_grid(horizon ~ n_assets) +
  geom_point(size=2) +  
  geom_line(size=.5) + 
  ylab('return') +
  theme_bw() +
  theme(legend.position="bottom")
print(p)
dev.off()
 
stop('plots completed')
#---- tables ----
tmp_monthly <- SR_summary[
  ic==max(ic) &  n_assets==100 & horizon=='monthly'
  ][
    , .(sharpe_mean=mean(sharpe))
    , by=.(`timing method`, sector, ic, `alpha type`)
    ][
      , .(`timing method`, sector, `alpha type`, sharpe_mean)
      ] %>%
  dcast(sector ~ `alpha type` + `timing method`)
tmp_monthly <- tmp_monthly[
  , `:=`(
    `buy/sell % improvement`=100*(`buy/sell_volatility`/`buy/sell_GMV`-1),
    `gaussian % improvement`=100*(`gaussian_volatility`/`gaussian_GMV`-1))][
      , c('sector', 'buy/sell_GMV', 'buy/sell_volatility', 'buy/sell % improvement', 
          'gaussian_GMV', 'gaussian_volatility', 'gaussian % improvement')
      , with=FALSE][order(sector)]

tmp_quarterly <- SR_summary[
  ic==max(ic) &  n_assets==100 & horizon!='monthly'
  ][
    , .(sharpe_mean=mean(sharpe))
    , by=.(`timing method`, sector, ic, `alpha type`)
    ][
      , .(`timing method`, sector, `alpha type`, sharpe_mean)
      ] %>%
  dcast(sector ~ `alpha type` + `timing method`)
tmp_quarterly <- tmp_quarterly[
  , `:=`(
    `buy/sell % improvement`=100*(`buy/sell_volatility`/`buy/sell_GMV`-1),
    `gaussian % improvement`=100*(`gaussian_volatility`/`gaussian_GMV`-1))][
      , c('sector', 'buy/sell_GMV', 'buy/sell_volatility', 'buy/sell % improvement', 
          'gaussian_GMV', 'gaussian_volatility', 'gaussian % improvement')
      , with=FALSE]

tmp_monthly[order(sector)] %>%
  xtable(caption='Sharpe Ratio of GMV targeting and volatility targeting and unit-dollar volatility scaling.',
         digits=c(0,0,2,2,1,2,2,1)) %>%
  print.xtable(include.rownames=FALSE) 

tmp_quarterly %>%
  xtable(caption='Sharpe Ratio of GMV targeting and volatility targeting and unit-dollar volatility scaling.',
         digits=c(0,0,2,2,1,2,2,1)) %>%
  print.xtable(include.rownames=FALSE) 
 
# average stock volatility by sector over time

RETS[, .(dispersion=sqrt(mean(spec_risk^2)))
     , by=.(date, sector)
     ][
       , list(lag=0:40, autocorr=acf(dispersion, plot=FALSE, lag.max=63)$acf[1:41])
       , by=sector
     ]  %>%
  ggplot(aes(x=lag, y=autocorr, group=sector, color=sector)) +
  geom_line()


 