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
  industrialsmaterials=c('Chemicals','Paper & Forest Products','Metals & Mining',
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
sectorindustries <- names(sectorindustries) %>% map(~ data.table(type=.x, FactorName=sectorindustries[[.x]])) %>% rbindlist
dates <- seq(from=as.Date('1998-01-01'), to=as.Date('2018-01-01'), by=1)
dir_data <- '~/Google Drive/Dropbox/latex/Portfolio Management for Fundamental Investors/figures/'

# 
# idioret_read <- function(dte){ 
#   cat(as.character(dte),'\n')
#   yr <- year(dte) 
#   mt <- month(dte) 
#   dy <- day(dte)
#   mt <- sprintf('%02i', mt)
#   dy <- sprintf('%02i', dy)
#   file_name <- glue('AXUS4-MH.{yr}{mt}{dy}.rsk')
#   path_root <- file.path('~/Google Drive/Axioma AXUS4', yr, mt, file_name)
#   if (file.exists(path_root)){ 
#     X_names <- fread(path_root, skip=5, sep='|', nrows = 1, header = F, data.table = F) 
#     X_names[1] <- 'ID'
#     X <- fread(path_root, skip=8, header = F, sep='|', data.table = F) %>%  
#       set_names(X_names) %>%
#       filter(`Estimation Universe`=="*") %>% 
#       select(ID, `Specific Risk`, `Specific Return`) %>%  
#       mutate(Date=dte) %>%
#       na.omit %>%
#       as_tibble() 
#     file_name <- glue('AXUS4-MH.{yr}{mt}{dy}.exp')
#     path_root <- file.path('~/Google Drive/Axioma AXUS4', yr, mt, file_name)
#     Y_names <- fread(path_root, skip=5, sep='|', nrows = 1, header = F, data.table = F) 
#     Y_names[1] <- 'ID'
#     Y <- fread(path_root, skip=7, header = F, sep='|', data.table = F) %>%  
#       set_names(Y_names) %>% 
#       select(c(-2:-14,-83)) %>%  
#       pivot_longer(cols=-ID, names_to="industry", values_to="index") %>%
#       na.omit() %>%
#       inner_join(X) %>% 
#       select(-index)  
#   } else {
#     Y <- NULL
#   }
#   Y
# }

# generates alphas with a certain angle with future
# realized returns
alpha_gen <- function(rets, ic){
  n <- length(rets)
  rets <- rets/sqrt(sum(rets^2))
  alpha  <- ic*rets + sqrt(1 - ic^2)*rnorm(n)/sqrt(n) 
  alpha/sqrt(sum(alpha^2))
}

sharpe_calc <- function(x) {
  mean(x)/sd(x)*sqrt(12)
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

if (FALSE){ 
  # PREPARES AND SAVES DATA
  #
  DF <- dates %>% map_df(idioret_read)
  DF <- as.data.table(DF)[, yearmonth:=paste0(year(Date),'-', sprintf('%2.2i', month(Date)))]
  # REALIZED IDIORISK and IDIORET BY yearmonth, ID
  DF2 <- copy(DF)[, .(Spec_Risk_Real=sd(`Specific Return`)*sqrt(252), 
                      Spec_Ret_Real=mean(`Specific Return`)*252, 
                      industry=industry[1]), 
                  by=.(ID, yearmonth)]
  # PREDICTED IDIORISK BY yearmonth, ID
  DF3 <- copy(DF)[, `:=`(nobs=.N, date_max=(Date==max(Date))), by=.(ID, yearmonth)
                  ][date_max == TRUE & nobs >= 15
                    ][, yearmonth:=paste0(year(Date+10),'-', sprintf('%2.2i', month(Date+10)))
                      ][, .(ID, yearmonth, `Specific Risk`)]
  DF4 <- merge(DF2, DF3, by=c('ID', 'yearmonth'), all=FALSE)[, year:=substr(yearmonth, 1, 4)] %>% 
    na.omit
  setnames(DF4, old="Specific Risk", new='Spec_Risk_Pred')
  DF4 <- DF4[order(ID, yearmonth)][, Spec_Risk_Real_Prev := lag(Spec_Risk_Real), by=ID]
  saveRDS(DF4, '~/Google Drive/Dropbox/latex/Portfolio Management for Fundamental Investors (1)/idioriskreturns.Rdata')

} else {
  DF4 <- readRDS('~/Google Drive/Dropbox/latex/Portfolio Management for Fundamental Investors (1)/idioriskreturns.Rdata')
}


# large industries
tmp_ind <- DF4 %$% 
  table( yearmonth , industry) %>% 
  apply(2, mean) %>% 
  sort 
industries_top12 <- tail(tmp_ind, 12) %>% names
industries_top30 <- tail(tmp_ind, 30) %>% names
if (FALSE){ 
  # estimates error of pred vs realized idio vols
  DF6 <- copy(DF4)[, 
                   .(num_obs = .N,
                     logmu = mean(log(Spec_Risk_Real/Spec_Risk_Pred)),  
                     logsigma = sd(log(Spec_Risk_Real/Spec_Risk_Pred)))
                   , by=.(industry)][, mu:= exp(logmu+logsigma^2/2)]
  DF6 %$% 
    data.frame(logmu = mean(logmu), logsigma = mean(logsigma))
  # average is logmu = -0.1 and logsigma = 0.43
  # plots against a log normal 
  A <- copy(DF4)[industry  %in% industries_top12][, 
                                     y:= log(Spec_Risk_Real/Spec_Risk_Pred)] 
  
  A %>%
    ggplot(aes(sample=y)) +
    stat_qq() + 
    stat_qq_line(size=.12, alpha=.4) +
    facet_wrap(~ industry) +
    theme_bw()
  
  # what is the estimation error due to finite samples?
  # much lower than what we observe  
  sim_logerr <- seq(100000) %>% map_dbl(~{  
    pred_vol <- rlnorm(1, 3.4, 0.5)/100/sqrt(252)
    error <- log(sd(rnorm(21, sd=pred_vol)/pred_vol))
    error
  })
  data.frame(logmu_sim = mean(sim_logerr), logsigma_sim = sd(sim_logerr))
}

# computes sharpe ratios based on different rules

DF4_ind_mean <- copy(DF4)[, .(Spec_Risk_Pred_ind = sqrt(mean(Spec_Risk_Pred^2))), by=.(industry, yearmonth)]
DF4 <- merge(DF4, DF4_ind_mean, by=c('industry', 'yearmonth'), all.x=TRUE)
DF4[, `:=`(Spec_Risk_Pred_shrink025 = sqrt(0.75*Spec_Risk_Pred^2 + 0.25*Spec_Risk_Pred_ind^2),
           Spec_Risk_Pred_shrink050 = sqrt(0.50*Spec_Risk_Pred^2 + 0.50*Spec_Risk_Pred_ind^2),
           Spec_Risk_Pred_shrink075 = sqrt(0.25*Spec_Risk_Pred^2 + 0.75*Spec_Risk_Pred_ind^2)
           )
           ]
ic <- rep(0.05, length=100)
SR <- ic %>% map_df( ~{ 
  ic <- .x
  DF7 <- copy(DF4)[
    , `:=`(alpha = alpha_gen(Spec_Ret_Real, ic))
    , by=.(industry, yearmonth)
    ][
      # , `:=`( 
      #   `Proportional` = alpha / sqrt(sum(alpha^2*Spec_Risk_Pred^2)),
      #   `Risk Parity` = alpha/Spec_Risk_Pred,
      #   `Mean Variance` = alpha/Spec_Risk_Pred^2 / sqrt(sum(alpha^2*Spec_Risk_Pred^2)),
      #   `Mean Variance (shrink 25%)` = alpha/Spec_Risk_Pred_shrink025^2 / sqrt(sum(alpha^2*Spec_Risk_Pred_shrink025^2)),
      #   `Mean Variance (shrink 50%)` = alpha/Spec_Risk_Pred_shrink050^2 / sqrt(sum(alpha^2*Spec_Risk_Pred_shrink050^2)),
      #   `Mean Variance (shrink 75%)` = alpha/Spec_Risk_Pred_shrink075^2 / sqrt(sum(alpha^2*Spec_Risk_Pred_shrink075^2))
      #   )
      , `:=`( # returns on GMV
        `Proportional` = alpha %>% {./sum(abs(.))},
        `Risk Parity` = (alpha/Spec_Risk_Pred) %>% {./sum(abs(.))},
        `Mean Variance` = (alpha/Spec_Risk_Pred^2) %>% {./sum(abs(.))},
        `Mean Variance (shrink 25%)` = (alpha/Spec_Risk_Pred_shrink025^2) %>% {./sum(abs(.))},
        `Mean Variance (shrink 50%)` = (alpha/Spec_Risk_Pred_shrink050^2) %>% {./sum(abs(.))},
        `Mean Variance (shrink 75%)` = (alpha/Spec_Risk_Pred_shrink075^2) %>% {./sum(abs(.))}
      )
      ]
  strat_names <- names(DF7)[-1:-13]
  DF8 <- DF7[
    , lapply(.SD, function(x) sum(x*Spec_Ret_Real))
    , by=.(industry, yearmonth)
    , .SDcols = strat_names
    ][
      , lapply(.SD, sharpe_calc)
      , by=.(industry)
      , .SDcols = strat_names
      ][, ic:=ic] 
  setcolorder(DF8, c('ic', setdiff(names(DF8), 'ic')))
  DF8
}) 

strat_names <- names(SR)[-1:-2]
DF <- SR[,  lapply(.SD, mean), by=.(ic, industry), , .SDcols = strat_names][, ic:=NULL]
DF$industry <- fct_relevel(DF$industry, DF$industry[order(DF$`Risk Parity`)])
 
# summary

sharpes_mean <- melt(DF[ , lapply(.SD, mean), , .SDcols = strat_names])
setnames(sharpes_mean, old='value', new='Sharpe (mean)')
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

# plots 
p <- DF %>%  
  filter(industry %in% industries_top30) %>%
  pivot_longer(cols=strat_names, names_to = 'Allocation Rule', values_to='Sharpe') %>% 
  filter(`Allocation Rule` %in% c('Proportional', 'Risk Parity', 'Mean Variance')) %>%
  ggplot(aes(x=industry, y=Sharpe, group=`Allocation Rule`, color=`Allocation Rule`)) +
  geom_point() +
  # geom_line() + 
  coord_flip() +
  theme_bw() + 
  theme(legend.position="bottom")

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

# parameters for the idiovol; average
# idiovol is 34%
DF4[, .(mu=mean(log(Spec_Risk_Pred)), sigma=sd(log(Spec_Risk_Pred))), by=.(industry)][, .(mean(mu), mean(sigma))]
#
#
n_periods <- 756
ic <- .1
n_assets_pars <- c(100) 
n_periods_train_pars  <- c(63)
perturbation_pars <- c(0)
logmu_risk <- 3.4
logsigma_risk_pars <- seq(from=0, to=.75, by=.25) # 0.5  #
simulation_pars <- 1:4000

out <- list(n_assets_pars, n_periods_train_pars, 
            perturbation_pars, logsigma_risk_pars, simulation_pars) %>% 
  cross %>%
  map(~ {
    # simulates previous returns and estimates volatilities
    c(n_assets, n_periods_train, perturbation_sd, logsigma_risk, simulation_id) %<-% .x
    sigma <- rlnorm(n_assets, meanlog = logmu_risk, sdlog = logsigma_risk)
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
    PnL
  })  %>%
  rbindlist

VOL_summary <- out[
  , .(`vol std. dev.` = mean(sigma_sd)), 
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

##############################################################
# simulates min-variance portfolios
#
n_assets_pars <- c(100, 200, 400)
n_periods_pars <- c(21)
n_periods_train_pars  <- c(128)
perturbation_pars <- c(0, 0.2, 0.4)
logmu_risk <- 3.4
logsigma_risk_pars <- seq(from=.3, to=.7, by=.2) # 0.5  #
simulation_pars <- 1:400

out <- list(n_assets_pars, n_periods_train_pars, perturbation_pars, logsigma_risk_pars, simulation_pars) %>% 
  cross %>%
  map_df(~ {
    # simulates previous returns and estimates volatilities
    c(n_assets, n_periods_train, perturbation_sd, logsigma_risk, simulation_id) %<-% .x
    sigma <- rlnorm(n_assets, meanlog = logmu_risk, sdlog = logsigma_risk)
    rets_previous <-
      outer(rep(1, n_periods_train), sigma) * matrix(rnorm(n_assets*n_periods_train), ncol=n_assets)
    Spec_Risk_Pred <- sqrt(colMeans(rets_previous^2))
    # optional: adds a bit of extra noise to simulate non-stationarity
    Spec_Risk_Pred <- Spec_Risk_Pred*rlnorm(n_assets, 0, perturbation_sd)
    #
    # simulates returns and estimates alpha
    rets <- outer(rep(1, n_periods), sigma) * matrix(rnorm(n_assets*n_periods), ncol=n_assets)
    Spec_Ret_Real <- colSums(rets)
    alpha <- rep(1, n_assets)
    portfolios <- list(
      raw = alpha,
      parity = alpha/Spec_Risk_Pred, 
      meanvar = alpha/Spec_Risk_Pred^2  
    ) %>%  map(~ {./sum(abs(.))})
    PnL <- as.data.frame(lapply(portfolios, function(x) sum(x*Spec_Ret_Real)))
    c(PnL$n_assets, PnL$n_periods_train, PnL$perturbation_sd, PnL$logsigma_risk, PnL$simulation_id) %<-% 
      c(n_assets, n_periods_train, perturbation_sd, logsigma_risk, simulation_id) 
    PnL
  })  

out <- as.data.table(out)

out <- as.data.table(out)
VOL_summary <- out[, lapply(.SD, sd), 
                  by=.(n_assets, n_periods_train, perturbation_sd, logsigma_risk), 
                  .SDcol=c('raw','parity','meanvar')]
VOL_summary_2 <- out[, lapply(.SD, sdsd, frac=.5), 
                     by=.(n_assets, n_periods_train, perturbation_sd, logsigma_risk), 
                   .SDcol=c('raw','parity','meanvar')]
setnames(VOL_summary_2, 
         old=c('raw','parity','meanvar'), 
         new=c('raw_sd','parity_sd','meanvar_sd'))

Y <- merge(VOL_summary, VOL_summary_2, by=c('n_assets', 'n_periods_train', 'perturbation_sd', 'logsigma_risk'))
round(Y,1)
 
Y[n_assets ==400 &  logsigma_risk == 0.5 & n_periods_train == 128] %>% round(1)

VOL_summary %>% 
  pivot_longer(cols=c('raw','parity','meanvar'), names_to = 'portfolio', values_to = 'vol') %>%
  lm(vol ~ portfolio + n_assets+ as.factor(n_periods_train) + perturbation_sd + logsigma_risk) %>%
  summary



(Y)