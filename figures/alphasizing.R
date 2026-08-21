library(tidyverse) 
library(magrittr)
library(zeallot)
library(lubridate) 
library(glue)
library(data.table)
library(tidyr)
library(xtable)
library(forcats)
 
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

sharpe_calc <- function(x) {
  mean(x, na.rm=TRUE)/sd(x, na.rm=TRUE)*sqrt(12)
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
RETS <- dir(dir_data, full.names = TRUE) %>%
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
                 , year_month:=substr(as.character(date),1,7)
                 ][
                   order(AxiomaID, date)
                   ][
                     , .(spec_ret=sum(`Specific Return`), 
                         spec_risk_pred=`Specific Risk`[1]/100/sqrt(12), 
                         spec_risk_real=sqrt(sum(`Specific Return`^2)),
                         ADV=`20-Day ADV`[1]/1e6),
                     by=.(AxiomaID, year_month)
                     ][
                       ADV > 2
                       ] 
    tmp <- merge(tmp, sectorclassification, by='AxiomaID', all.x=TRUE)  
    tmp
  }) %>%
  rbindlist
RETS <- RETS[year_month <= '2020-01']

# computes sharpe ratios based on different rules
vol_sector_means <- RETS[, .(spec_risk_sector = mean(spec_risk_pred),
                             spec_risk_sector_real = mean(spec_risk_real)), 
                         by=.(sector, year_month)]

copy(vol_sector_means)[, Date:=as.Date(paste0(year_month,'-01'))] %>%
  ggplot(aes(x=Date,y=spec_risk_sector, color=sector, group=sector)) + 
  geom_line() 

RETS <- merge(RETS, vol_sector_means, by=c('sector', 'year_month'), all.x=TRUE)

strat_names <- c('Proportional','Risk Parity','Mean Variance',
                 'Mean Variance (shrink 25%)','Mean Variance (shrink 50%)',
                 'Mean Variance (shrink 75%)',
                 'Risk Parity Realized',
                 'Mean Variance Realized',
                 'Mean Variance Realized (shrink 25%)',
                 'Mean Variance Realized (shrink 50%)',
                 'Mean Variance Realized (shrink 75%)',
                 'Proportional (const vol)',
                 'Risk Parity (const vol)',
                 'Mean Variance (const vol)',
                 'Mean Variance (shrink 25%) (const vol)',
                 'Mean Variance (shrink 50%) (const vol)',
                 'Mean Variance (shrink 75%) (const vol)'
                 )

#---- sharpe simulation ----
# the results are independent of ic value
par_list <- as.data.table(
  expand.grid(ic=c(0.05), 
              n_assets=c(50,100,200), 
              equalsized_flag=c(TRUE, FALSE),
              n_simulations=1:100)) %>%
  split(., 1:nrow(.))

   
SR_sim <- par_list %>% 
  map( ~{ 
    ic <- .x$ic
    n_assets <- .x$n_assets 
    equalsized_flag <- .x$equalsized_flag 
    cat(.x$n_simulations,'\n')
    alphas <- copy(RETS)[
      , `:=`(alpha = alpha_gen(spec_ret, ic, n_assets, equalsized_flag=equalsized_flag)  )
      , by=.(sector, year_month)
      ] 
    # browser()
    portfolios <- alphas[
        , `:=`(  
          `Proportional` = alpha/sum(abs(alpha)),
          `Risk Parity` = risk_parity_calc(alpha,spec_risk_pred, normalize='gmv'),
          `Mean Variance` = mean_variance_calc(alpha,spec_risk_pred, spec_risk_sector, p = 0, normalize='gmv'),
          `Mean Variance (shrink 25%)` = mean_variance_calc(alpha,spec_risk_pred, spec_risk_sector, p = .25, normalize='gmv'),
          `Mean Variance (shrink 50%)` = mean_variance_calc(alpha,spec_risk_pred, spec_risk_sector, p = .50, normalize='gmv'),
          `Mean Variance (shrink 75%)` = mean_variance_calc(alpha,spec_risk_pred, spec_risk_sector, p = .75, normalize='gmv'),
          `Risk Parity Realized` = risk_parity_calc(alpha,spec_risk_real, normalize='gmv'),
          `Mean Variance Realized` = mean_variance_calc(alpha,spec_risk_real, spec_risk_sector, p = 0, normalize='gmv'),
          `Mean Variance Realized (shrink 25%)` = mean_variance_calc(alpha,spec_risk_real, spec_risk_sector, p = .25, normalize='gmv'),
          `Mean Variance Realized (shrink 50%)` = mean_variance_calc(alpha,spec_risk_real, spec_risk_sector, p = .50, normalize='gmv'),
          `Mean Variance Realized (shrink 75%)` = mean_variance_calc(alpha,spec_risk_real, spec_risk_sector, p = .75, normalize='gmv'), 
          `Proportional (const vol)` = alpha/norm_calc(alpha*spec_risk_pred, 2),
          `Risk Parity (const vol)` = risk_parity_calc(alpha,spec_risk_pred, normalize='vol'),  
          `Mean Variance (const vol)` = mean_variance_calc(alpha,spec_risk_pred, spec_risk_sector, p = 0, normalize='vol'),
          `Mean Variance (shrink 25%) (const vol)` = mean_variance_calc(alpha,spec_risk_pred, spec_risk_sector, p = .25, normalize='vol'),
          `Mean Variance (shrink 50%) (const vol)` = mean_variance_calc(alpha,spec_risk_pred, spec_risk_sector, p = .50, normalize='vol'),
          `Mean Variance (shrink 75%) (const vol)` = mean_variance_calc(alpha,spec_risk_pred, spec_risk_sector, p = .75, normalize='vol'))
        , by=.(sector, year_month)
        ]
    performance <- portfolios[
          , lapply(.SD, function(x) sum(x*spec_ret, na.rm=T))
          , by=.(sector, year_month)
          , .SDcols = strat_names
          ][
            , lapply(.SD, sharpe_calc)
            , by=sector
            , .SDcols = strat_names
            ][, `:=`(ic=ic, n_assets=n_assets, equalsized_flag=equalsized_flag)] 
    performance
  }) %>%
  rbindlist 

SR_sim_long <- melt(SR_sim, id.vars = c('ic','n_assets', 'equalsized_flag','sector'), 
           variable.name = 'method', value.name = 'sharpe')

SR_summary <- SR_sim_long[, .(sharpe_mean=mean(sharpe), sharpe_sd=2*sd(sharpe)/sqrt(.N))
                 , by=.(ic, n_assets, equalsized_flag, sector, method)]
 
#---- plots ----
pdf(file.path(dir_figures, 'alpha_sizing_ic0_05.pdf'), width=12, height=4)
p <- SR_summary[equalsized_flag==FALSE & 
                  method %in% c('Proportional', 'Risk Parity', 'Mean Variance', 
                                'Mean Variance (shrink 25%)', 'Mean Variance (shrink 50%)', 
                                'Mean Variance (shrink 75%)')]  %>%
  ggplot(aes(x=sector, y=sharpe_mean, shape=method, group=method, color=method)) +
  facet_grid(~ n_assets) +
  geom_point(size=2) +  
  geom_line(size=.5) + 
  ylab('sharpe') +
  theme_bw() +
  theme(legend.position="bottom")
print(p)
dev.off() 
pdf(file.path(dir_figures, 'alpha_sizing_signed_ic0_05.pdf'), width=12, height=4)
p <- SR_summary[equalsized_flag==TRUE & 
                  method %in% c('Proportional', 'Risk Parity', 'Mean Variance', 
                                'Mean Variance (shrink 25%)', 'Mean Variance (shrink 50%)', 
                                'Mean Variance (shrink 75%)')]  %>%
  ggplot(aes(x=sector, y=sharpe_mean, shape=method, group=method, color=method)) +
  geom_point(size=2) +  
  geom_line(size=.5) + 
  ylab('sharpe') +
  facet_grid(~ n_assets) +
  theme_bw() +
  theme(legend.position="bottom")
print(p)
dev.off() 

pdf(file.path(dir_figures, 'alpha_sizing_predvsrealizedvol_ic0_05.pdf'), width=12, height=4)
p <- SR_summary[equalsized_flag==FALSE & 
                  method %in% c('Proportional', 'Risk Parity', 'Mean Variance', 
                                'Mean Variance (shrink 25%)', 'Mean Variance (shrink 50%)', 
                                'Mean Variance (shrink 75%)')] %>%
  ggplot(aes(x=sector, y=sharpe_mean, shape=method, group=method, color=method)) +
  geom_point(size=2) +  
  geom_line(size=.5) + 
  ylab('sharpe') +
  facet_grid(~ n_assets) +
  theme_bw() +
  theme(legend.position="bottom")
print(p)
dev.off() 
pdf(file.path(dir_figures, 'alpha_sizing_predvsrealizedvol_signed_ic0_05.pdf'), width=12, height=4)
p <- SR_summary[equalsized_flag==FALSE & 
                  method %in%  c('Proportional', 'Risk Parity Realized', 
                                 'Mean Variance Realized', 'Mean Variance Realized (shrink 25%)', 
                                 'Mean Variance Realized (shrink 50%)', 'Mean Variance Realized (shrink 75%)') ]  %>%
  ggplot(aes(x=sector, y=sharpe_mean, shape=method, group=method, color=method)) +
  geom_point(size=2) +  
  geom_line(size=.5) + 
  ylab('sharpe') +
  facet_grid(~ n_assets) +
  theme_bw() +
  theme(legend.position="bottom")
print(p)
dev.off() 

#---- tables ----
tmp <- SR_summary[n_assets==100, .(sharpe_mean=mean(sharpe_mean)), by=.(method, ic, equalsized_flag)
                  ][
                    ic==max(ic)
                    ][
                      , .(method, equalsized_flag, sharpe_mean)
                      ] %>%
  dcast(method ~ equalsized_flag) %>%
  {.[order(-`FALSE`)]} %>%
  set_names(c('method','gaussian alpha', 'equal weighted alpha')) 

# comparing gmv scaling and vol scaling over time
copy(tmp)[
  !grepl('Realized', method), .(method, `gaussian alpha`)
  ][
    , `time scaling`:=ifelse(grepl('const vol', method), 'vol scaling', 'gmv scaling')
    ][
      ,method:=sub(' \\(const vol\\)','', method) 
      ][] %>%
  dcast(method ~ `time scaling`, value.var='gaussian alpha') %>%
  {.[order(-`gmv scaling`)][,`% improvement`:= 100*(`vol scaling`/`gmv scaling`-1)][]} %>%
  xtable(caption='Sharpe Ratio of unit-GMV and unit-dollar volatility scaling.',
         digits=c(0,0,2,2,0)) %>%
  print.xtable(include.rownames=FALSE) 

# basic performance based on predicted vol
copy(tmp)[
  !grepl('const vol|Realized', method), .(method, `gaussian alpha`, `equal weighted alpha`)
  ][order(-`equal weighted alpha`)
    ][
      , `:=`(`% loss gaussian alpha`= 100*(1-`gaussian alpha`/`gaussian alpha`[1]),
             `% loss equal weighted alpha`= 100*(1-`equal weighted alpha`/`equal weighted alpha`[1]))
      ][] %>% 
  xtable(caption='Sharpe Ratios of unit-GMV and unit-dollar vol.', 
         digits=c(0,0,2,2,0,0)) %>%
  print.xtable(include.rownames=FALSE)

# performance of rules based on realized vol
copy(tmp)[
  grepl('Realized|Proportional', method) & !grepl('const vol', method), .(method, `gaussian alpha`, `equal weighted alpha`)
  ][
    order(-`equal weighted alpha`)
    ][
      , `:=`(`%loss gaussian alpha`= 100*(1-`gaussian alpha`/`gaussian alpha`[1]),
             `%loss equal weighted alpha`= 100*(1-`equal weighted alpha`/`equal weighted alpha`[1])) 
      ][] %>% 
  xtable(
    digits=c(0,0,2,2,0,0),
    caption='Sharpe Ratio of different strategies using predicted vol.' 
    ) %>%
  print.xtable(include.rownames=FALSE)

# side to side comparison predicted vs realized
copy(tmp)[
  !grepl('const vol|Proportional', method), .(method, `gaussian alpha`)
  ][
    , type:=ifelse(grepl('Realized', method), 'Realized', 'Predicted')][
      , method:=gsub(' Realized','', method)
      ] %>% 
  dcast( method ~ type, value.var='gaussian alpha') %>%
  {.[
       order(-Predicted)
       ]} %>%
  xtable(digits=c(0,0,2,2),
         caption='Sharpe Ratio of different rules using predicted vs realized volatilities.' ) %>%
  print.xtable(include.rownames=FALSE)

stop('xxxx') 

sharpes_mean <- melt(DF, id.vars = c('ic','sector'), value.name = 'sharpe') 
sharpes_sd <- melt(DF[ , lapply(.SD, sd), , .SDcols = strat_names])
setnames(sharpes_sd, old='value', new='Sharpe (stderr)')
sharpes <- merge(sharpes_mean, sharpes_sd, by='variable')[order(`Sharpe (mean)`)]
setnames(sharpes, old='variable', new='rule')
xtable(sharpes) %>% print(include.rownames=F)

# is the improvement related to breadth? No
A1 <- copy(DF)[
  , improvement:= `Risk Parity`/ `Mean Variance`
  ][
    order(-improvement), .(industry, improvement)
    ]
A2 <- DF4[, .(n=.N), by= .(industry, yearmonth)][, .(n=mean(n)), by=industry] 
A3 <- merge(A1, A2, by='industry')[order(-improvement)]
A3 %$% cor(n, improvement)

pdf('~/Google Drive/Dropbox/latex/Portfolio Management for Fundamental Investors (1)/figures/sizing_industry_comparison.pdf', 
    height=6, width=9)
print(p)
dev.off()

#
tmp <- copy(DF)
setnames(tmp, old='raw', new='proportional') 
tmp <- tmp[, `:=`(meanvar=meanvar/meanvar, 
                       equalsize=equalsize/meanvar,
                  proportional=proportional/meanvar, 
                       parity=parity/meanvar )][
                         ,.( meanvar=mean(meanvar), 
                             equalsize = mean(equalsize), 
                             proportional=mean(proportional), 
                             parity=mean(parity))][
                               ,`:=`(meanvar=meanvar/meanvar,
                                     equalsize=equalsize/meanvar,
                                     proportional=proportional/meanvar,
                                     parity=parity/meanvar)
                               ][]
 
# 
# SR %>% 
#   # filter(industry == 'Construction & Engineering') %>%
#   pivot_longer(cols=c('equalsize','raw','parity','meanvar'), names_to = 'type') %>%
#   ggplot(aes(x=ic, y=value, group=type,color=type))+
#   geom_line() +
#   # geom_smooth(se = F) +
#   facet_wrap(~ industry) +
#   theme(legend.position = 'None')



######################################
# different approach: simulation
#
# parameters for the idiovol; average
# idiovol is 34%
#
n_periods <- 756 # three years investment period
ic <- .1
n_assets_pars <- c(100) 
n_periods_train_pars  <- 63
perturbation_pars <- c(0)
avg_vol <- .30
logmu_risk <- 3.4
logsigma_risk_pars <- seq(from=0, to=.5, by=.1) # 0.5  #
simulation_pars <- 1:5000

out <- list(n_assets_pars, n_periods_train_pars, 
            perturbation_pars, logsigma_risk_pars, simulation_pars) %>% 
  cross %>%
  map(~ {
    # simulates previous returns and estimates volatilities
    c(n_assets, n_periods_train, perturbation_sd, logsigma_risk, simulation_id) %<-% .x
    # volatilities are lognormally distributed 
    sigma <- rlnorm(n_assets, meanlog = logmu_risk, sdlog = logsigma_risk)
    sigma <- sigma*avg_vol/mean(sigma)
    rets_previous <-
      outer(rep(1, n_periods_train), sigma) * matrix(rnorm(n_assets*n_periods_train), ncol=n_assets)
    Spec_Risk_Pred <- sqrt(colMeans(rets_previous^2))
    # optional: adds a bit of extra noise to simulate non-stationarity
    Spec_Risk_Pred <- Spec_Risk_Pred*rlnorm(n_assets, 0, perturbation_sd)
    # simulates returns and estimates alpha
    rets <- outer(rep(1, n_periods), sigma) * matrix(rnorm(n_assets*n_periods), ncol=n_assets)
    Spec_Ret_Real <- colSums(rets)
    alpha = alpha_gen(Spec_Ret_Real, ic)
    portfolios <- list(
      Proportional = alpha / sqrt(sum(alpha^2*Spec_Risk_Pred^2)),
      `Risk Parity` = alpha/Spec_Risk_Pred, 
      `Mean Variance perfect` = alpha/sigma^2 / sqrt(sum(alpha^2/sigma^2)),
      `Mean Variance` = alpha/Spec_Risk_Pred^2 / sqrt(sum(alpha^2/Spec_Risk_Pred^2))
    )  #%>% map(~ {./sum(abs(.))})  # unit GMV (optional, results don't change)
    PnL <- as.data.table(lapply(portfolios, function(x) sum(x*Spec_Ret_Real)))
    PnL$simulation <- simulation_id
    PnL$n_periods <- n_periods
    PnL$n_periods_train <- n_periods_train
    PnL$n_assets <- n_assets
    PnL$perturbation_sd <- perturbation_sd
    PnL$logsigma_risk <- logsigma_risk
    PnL$sigma_sd <- sd(sigma)
    PnL$sigma_mean <- mean(sigma)
    PnL
  })  %>%
  rbindlist

VOL_summary <- out[
  , .(`vol std. dev.` = mean(sigma_sd), `vol mean` = mean(sigma_mean)), 
  by=.(n_assets, n_periods_train, perturbation_sd, logsigma_risk)]
SR_summary <- out[
  , lapply(.SD, sharpe_calc ), 
  by=.(n_assets, n_periods_train, perturbation_sd, logsigma_risk), 
  .SDcol=c( "Proportional","Risk Parity","Mean Variance", "Mean Variance perfect")] 
SR_summary <- merge(SR_summary, 
                    VOL_summary, 
                    by=c('n_assets', 'n_periods_train', 'perturbation_sd', 'logsigma_risk'))       
SR_summary[, .(`vol std. dev.`, Proportional, 
               `Risk Parity`, `Mean Variance`, `Mean Variance perfect`)] %>% 
  xtable(include.rownames=FALSE)
 
 