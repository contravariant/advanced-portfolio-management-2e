library(data.table)
library(lubridate)
library(purrr)
library(roll)
library(forecast)
library(magrittr)
library(ggplot2)
library(dplyr)
library(ggrepel)
library(R.devices)
library(xtable)
library(digest)
RobustHoltWinters <- function (x, lambda_1=1/63, lambda_2=0, lambda_3=0, period=63,
                               width=NULL, n_sigmas=18, min_obs=NULL){
  require(roll)  
  phi <- function(x, n_sigmas) sign(x) * pmin(abs(x), n_sigmas)
  if (is.null(width)) width <- floor(3/lambda_1)
  if (is.null(min_obs)) min_obs <- floor(width/2) 
  x_median <- roll_median(x, width = width, min_obs = 1)  
  sigma <- roll_median(abs(x - x_median), width = width, min_obs = min_obs) 
  n_obs <- length(x)
  y <- rep(0, n_obs)
  growth <- y
  level <- y
  season <- y 
  # Using Gelpers' notation  
  for (i in (min_obs+1):n_obs){ 
    # robust censoring
    y_star <- phi( (x[i] - y[i-1])/sigma[i-1], n_sigmas )*sigma[i-1] + y[i-1]  
    # level equation
    level[i] = lambda_1 * (y_star - season[i - period]) + 
      (1 - lambda_1) * (level[i - 1] + growth[i - 1]) 
    # growth equation
    growth[i] = lambda_2 * (level[i] - level[i - 1]) + (1 - lambda_2) * growth[i - 1]
    # season equation
    season[i] = lambda_3 * (y_star - level[i]) + (1 - lambda_3) * season[i - period]
  }
  browser()
  level + growth + season
}


alpha_estimate <- function(x, x_min, tail=c('right', 'left')){
  tail <- match.arg(tail)
  if (tail=='left') x <- -x
  x_pos <- x[x > x_min]/x_min
  n <- length(x_pos)
  out <- 1+n/sum(log(x_pos))
  ifelse(n > 1, out, NA_real_)
}

generate_portfolio <- function(n_uni, n_assets = 100){
  m <- round(n_assets/2)
  n_ssets <- m*2
  a <- c(rep(1, m), rep(-1, m), rep(0, n_uni - n_assets))
  w <- sample(a) 
  w/sum(abs(w))
}

enumerate <- function(.lst){
  lapply(names(.lst), function(x) list(name=x, body=.lst[[x]]))
}

assign_industry <- function(A){
  all_industries <- list(
    technology = c(
      'Software', 'Communications Equipment', 'Technology Hardware, Storage & Peripherals', 
      'Electronic Equipment, Instruments & Components', 'Semiconductors & Semiconductor Equipment', 
      'Diversified Telecommunication Services', 'Wireless Telecommunication Services', 
      'Internet Software & Services', 'IT Services'
    ),
    energy = c(
      'Electric Utilities', 'Gas Utilities', 'Multi-Utilities', 'Water Utilities', 
      'Independent Power and Renewable Electricity Producers', 
      'Energy Equipment & Services', 'Oil, Gas & Consumable Fuels'
    ),
    industrials = c(  
      'Chemicals', 'Construction Materials', 'Containers & Packaging', 'Metals & Mining', 
      'Paper & Forest Products', 'Aerospace & Defense', 'Building Products', 
      'Construction & Engineering', 'Electrical Equipment', 'Industrial Conglomerates', 
      'Machinery', 'Trading Companies & Distributors', 'Commercial Services & Supplies', 
      'Professional Services', 'Air Freight & Logistics', 'Airlines', 'Marine', 'Road & Rail', 
      'Transportation Infrastructure', 'Auto Components', 'Automobiles'
    ),
    consumer = c(
      'Household Durables',  'Leisure Products', 
      'Textiles, Apparel & Luxury Goods', 'Hotels, Restaurants & Leisure',
      'Diversified Consumer Services', 'Media', 'Distributors', 'Internet & Direct Marketing Retail', 
      'Multiline Retail', 'Specialty Retail', 'Food & Staples Retailing', 'Beverages', 
      'Food Products', 'Tobacco', 'Household Products', 'Personal Products'
    ),
    healthcare = c( 
      'Health Care Equipment & Supplies', 'Health Care Providers & Services', 'Health Care Technology',
      'Biotechnology', 'Pharmaceuticals', 'Life Sciences Tools & Services'
    ),
    finance = c(
      'Equity Real Estate Investment Trusts (REITs)', 'Real Estate Management & Development',
      'Banks', 'Thrifts & Mortgage Finance', 'Diversified Financial Services', 'Consumer Finance', 
      'Capital Markets', 'Mortgage Real Estate Investment Trusts (REITs)', 'Insurance' 
    ))
  A$sector <- ''
  for (.sector in enumerate(all_industries)){
    cat(.sector$name,'\n')
    B <- as.matrix(A[, unlist(all_industries), with=FALSE])
    A$ind <- (apply(B[, .sector$body], 1, sum))
    A <- A[, sector:=ifelse(ind, .sector$name, sector)]
  }
  A$ind <- NULL 
  A
}
#---- power-law chart ----
work_dir <- '~/Google Drive/Dropbox/latex/Portfolio Management for Fundamental Investors/figures/'
n_obs <- 200
x <- seq(from=1, to=6, length=n_obs)
y_norm <- exp(-x^2/2)/exp(-1/2)
y_pareto4 <- 1/x^4
y_pareto7 <- 1/x^7
DT <- data.table(x, y_norm, y_pareto4, y_pareto7)
p_lin <- DT %>% 
  ggplot() + 
  geom_line(aes(x=x, y=y_norm, linetype='solid')) + 
  geom_line(aes(x=x, y=y_pareto4, linetype='dashed')) + 
  geom_line(aes(x=x, y=y_pareto7, linetype='dotted')) + 
  theme_bw() + 
  ylab('density') +
  theme(legend.position='none')
p_log <- p_lin +  scale_y_continuous(trans = 'log10')  

devEval(c("pdf", "eps"), name=file.path(work_dir, 'normal_pareto_linear'),
width=7, height=5, {print(p_lin)})
devEval(c("pdf", "eps"), name=file.path(work_dir, 'normal_pareto_log'),
        width=7, height=5, {print(p_log)})  
 
#---- ASSET ANALYSIS ----
work_dir <- '~/Google Drive/Dropbox/latex/Portfolio Management for Fundamental Investors/figures/assetdata/'
figure_dir <- '~/Google Drive/Dropbox/latex/Portfolio Management for Fundamental Investors/figures/'
min_adv <- 1e7
filenames <- dir(work_dir, full.names = FALSE)

A <- filenames %>% 
  map(~ {
    cat('processing file', .x,'\n')
    A <- fread(file.path(work_dir, .x))[
      `20-Day ADV` > min_adv
      ]
    A <- assign_industry(A)[
      , .(AxiomaID, date,  `20-Day ADV`, 
          `Specific Risk`, `Specific Return`, sector)
      ]
    setnames(A, 
             old=c('20-Day ADV', 'Specific Return'),
             new=c('ADV', 'ret'))
    A[, `:=`(ADV=ADV/1e6, ret=ret)]
    A
  }) 
A %<>% rbindlist
A[, date:=as.Date(date)]
A[, `Specific Risk`:= `Specific Risk`/100/sqrt(252)] 
outliers <- A[abs(ret)> 1][['AxiomaID']]
# these are suspicious observations: large returns, with less than
# six months of data. 0.03% of total observations.
badassets <- A[AxiomaID %in% outliers][, .(n_obs=.N), by=AxiomaID][n_obs <= 126]
# this is an asset with 22 returns and a massive outlier
A <- A[!(AxiomaID %in% badassets$AxiomaID)]
# normalizes within the sector
A[
  , `:=`(ret_z=ret/`Specific Risk`, ret_uncond=ret/sd(ret) )
  , by=sector
  ]

A <- A[order(date)]
sqrt(cumsum(A$ret^2)/1:nrow(A)) %>% plot(type='l')

A[, ym := substr(date,1,7)]
A_m <- A[, .(ret=sum(ret), 
                   `Specific Risk`=sqrt(sum(`Specific Risk`^2)), 
                   n_obs=.N), 
               by=.(ym, AxiomaID, sector)][
                 , ret_z:=ret/`Specific Risk`
                 ]


# bias on all assets by sector
alphaidio_summary_by_sector <- seq(from=3, to=3, length=1) %>%
  map(~ {
    rbind(
      A[
        , .(type='conditional', side='right', x_min=.x, 
            alpha = alpha_estimate(ret_z, .x, 'right'), n_obs=sum((ret_z)>.x)) 
        , by=sector],
      A[
        , .(type='unconditional', side='right', x_min=.x,
            alpha = alpha_estimate(ret_uncond, .x, 'right'), n_obs=sum((ret_uncond)>.x))
        , by=sector],
      A[
        , .(type='conditional', side='left', x_min=.x, 
            alpha = alpha_estimate(ret_z, .x, 'left'), n_obs=sum((-ret_z) >.x)) 
        , by=sector],
      A[
        , .(type='unconditional', side='left', x_min=.x,
            alpha = alpha_estimate(ret_uncond, .x, 'left'), n_obs=sum((-ret_uncond)>.x))
        , by=sector]
    )
  }) %>% 
  rbindlist %>%
  na.omit %>% 
  { .[, `:=`(std.err.=  1.96*(alpha-1)/sqrt(n_obs))
      ][
        , .(type, side, sector, x_min, n_obs, alpha, std.err.)
        ]
  }

alphaidio_summary_by_sector[
  type=='unconditional'
  ][
    , var:=paste0(round(alpha, 2), '+', round(std.err., 2))
    ] %>%
  dcast(sector ~ side, value.var='var') 
 




# bias on all assets
y <- cummax(abs(A_m$ret)^2)/cumsum(abs(A_m$ret)^2)
plot(y, type='l')
port_stats_monthly <- (1:500) %>% 
  map(~ {
    n_port <- .x
    cat(n_port,'\n')
    tmp <- copy(A_m)[
      , `:=`(weight= generate_portfolio(.N, n_assets=100))
      , by=ym
      ][
        , .(ret=sum(weight*ret), 
            gmv=sum(abs(weight)),
            vol=sqrt(sum(`Specific Risk`^2*weight^2))), by=.(ym)
        ][ 
          , `:=`(n_port=n_port, `zscored portfolio return` = ret/vol, 
                 `standard normal` = rnorm(.N))
          ]  
    tmp
  }) %>% 
  rbindlist
 

alphaidio_summary_monthlyportfolio <- seq(from=2, to=5, length=7) %>%
  map(~ {
    rbind(
      port_stats_monthly[
        , .(type='conditional', side='right', x_min=.x, 
            alpha = alpha_estimate(`zscored portfolio return`, .x, 'right'), 
            n_obs=sum((`zscored portfolio return`)>.x)) 
        ], 
      port_stats_monthly[
        , .(type='conditional', side='left', x_min=.x, 
            alpha = alpha_estimate(`zscored portfolio return`, .x, 'left'), 
            n_obs=sum((`zscored portfolio return`)>.x)) 
        ])
  }) %>% 
  rbindlist %>%
  na.omit %>% 
  { .[, `:=`(std.err.=  1.96*(alpha-1)/sqrt(n_obs))
      ][
        , .(type, side, sector, x_min, n_obs, alpha, std.err.)
        ]
  }

alphaidio_summary_monthlyportfolio[order(type, side, x_min)]



alphaidio_summary_monthlyportfolio[
  type=='unconditional'
  ][
    , var:=paste0(round(alpha, 2), '+', round(std.err., 2))
    ] %>%
  dcast(sector ~ side, value.var='var') 


bias_stat <- sd(port_stats_monthly$`zscored portfolio return`) 
mu_stat <- mean(port_stats_monthly$`zscored portfolio return`) 
port_stats_monthly[, `standard normal`:=mu_stat+`standard normal`*bias_stat]
port_stats_monthly_long <- melt(port_stats_monthly, 
     id.vars = 'ym', 
     measure.vars=c('zscored portfolio return', 'standard normal'),
     value.name = 'value')
(
  p <- port_stats_monthly_long %>% 
    ggplot(aes(value, group=variable, linetype=variable))+
    geom_density(adjust=2) + 
    theme_bw()  
  )  

toEPS(file.path(figure_dir, 'portfolio_bias_histogram'),
      height=7, width=10,
      {print(p)})
toPDF(file.path(figure_dir, 'portfolio_bias_histogram'),
      height=7, width=10,
      {print(p)})



monthly_quantiles <- rbind(
port_stats_monthly[, .(type='simulation',
               `95th percentile`=quantile(`zscored portfolio return`, .95),
               `99th percentile`=quantile(`zscored portfolio return`, .99),
               `999th percentile`=quantile(`zscored portfolio return`, .999))],
data.table(type='normal approximation',
           `95th percentile`=qnorm(.95),
           `99th percentile`=qnorm(.99),
           `999th percentile`=qnorm(.999))
)

# daily portfolios
alphaidio_summary_dailyportfolio <- list()
for (.breadth in  c(10,50,100,200)){ 
  cat(.breadth, '\n')
  port_stats_daily <- (1:20) %>%  
    map(~ {
      n_port <- .x
      cat(n_port,'\n')   
      A[
        , `:=`(breadth=.breadth,weight= generate_portfolio(.N, n_assets=.breadth))
        , by=date
      ][
        , .(ret=sum(weight*ret), 
            gmv=sum(abs(weight)),
            vol=sqrt(sum(`Specific Risk`^2*weight^2))), by=.(date, breadth)
      ][ 
        , `:=`(n_port=.x, `zscored portfolio return` = ret/vol, 
               ret_gmv = ret/.breadth, 
               `standard normal` = rnorm(.N))
      ]   
    }) %>% 
    rbindlist
  alphaidio_summary_dailyportfolio[[digest(.breadth)]] <- seq(from=3, to=3, length=1) %>%
    map(~ {
      rbind(
        port_stats_daily[
          , .(type='conditional', side='right', x_min=.x, 
              alpha = alpha_estimate(`zscored portfolio return`, .x, 'right'), 
              alpha_gmv = alpha_estimate(ret_gmv, .x, 'right'), 
              n_obs=sum((`zscored portfolio return`)>.x)), by=breadth 
        ], 
        port_stats_daily[
          , .(type='conditional', side='left', x_min=.x, 
              alpha = alpha_estimate(`zscored portfolio return`, .x, 'left'), 
              alpha_gmv = alpha_estimate(ret_gmv, .x, 'left'), 
              n_obs=sum((`zscored portfolio return`)>.x)), by=breadth
        ])
    }) %>% 
    rbindlist %>%
    na.omit %>% 
    { .[, `:=`(std.err.=  1.96*(alpha-1)/sqrt(n_obs),std.err.gmv=  1.96*(alpha_gmv-1)/sqrt(n_obs))
    ][
      , .(type, side, breadth, x_min, n_obs, alpha, std.err., std.err.gmv)
    ]
    }
}
alphaidio_summary_dailyportfolio %<>% rbindlist

alphaidio_summary_dailyportfolio[order(type, breadth, side, x_min)]

alphaidio_summary_dailyportfolio[
  type=='unconditional'
  ][
    , var:=paste0(round(alpha, 2), '+', round(std.err., 2))
    ] %>%
  dcast(breadth ~ side, value.var='var') 



alpha_summary_monthly <- seq(from=2, to=4, by=.2) %>%
  map(~ 
        port_stats_daily[, .(
          x_min=.x,
          alpha_right = alpha_estimate(`zscored portfolio return`, .x, 'right'),
          alpha_left = alpha_estimate(`zscored portfolio return`, .x, 'left'))
          ]) %>%
  rbindlist

alpha_summary_daily <- seq(from=2, to=4, by=.2) %>%
  map(~ 
        port_stats_daily[, .(
          x_min=.x,
          alpha_right = alpha_estimate(`zscored portfolio return`, .x, 'right'),
          alpha_left = alpha_estimate(`zscored portfolio return`, .x, 'left'))
          ]) %>%
  rbindlist

portfolio_quantiles <- rbind(
  port_stats_daily[, .(type='daily portfolios simulation',
                 `95th percentile`=quantile(`zscored portfolio return`, .95),
                 `99th percentile`=quantile(`zscored portfolio return`, .99),
                 `999th percentile`=quantile(`zscored portfolio return`, .999))],
  port_stats_monthly[, .(type='monthly portfolios simulation',
                         `95th percentile`=quantile(`zscored portfolio return`, .95),
                         `99th percentile`=quantile(`zscored portfolio return`, .99),
                         `999th percentile`=quantile(`zscored portfolio return`, .999))],
  data.table(type='normal returns',
             `95th percentile`=qnorm(.95),
             `99th percentile`=qnorm(.99),
             `999th percentile`=qnorm(.999))
)



# pooled 
B <- copy(A)[
  ,.(AxiomaID=AxiomaID, date, `Specific Risk`, ret)
  ][
    ,ret_z := ret/`Specific Risk` 
    ]

alpha_summary <- seq(from=3, to=5, by=.2) %>% 
  map(~ {
    (tmp <- B[
      , .(alpha = alpha_estimate(abs(ret_z), .x, 'right'), n_obs=sum(abs(ret_z)>.x))
  
      ][, x_min:=.x] %>% na.omit )
  }) %>%
  rbindlist 
alpha_summary[, `:=`(alpha_lower=alpha - 1.96*(alpha-1)/sqrt(n_obs), 
                   alpha_upper=alpha + 1.96*(alpha-1)/sqrt(n_obs)
                   )][, .(x_min, n_obs, alpha, alpha_lower, alpha_upper)]
B %>% sample_n(1e6) %$% hist(ret, breaks=200)
 
#---- FACTOR ANALYSIS ----
work_dir <- '~/Google Drive/Dropbox/latex/Portfolio Management for Fundamental Investors/figures/factordata/'

filenames <- dir(work_dir, full.names = FALSE)
FRET <- filenames %>% 
  map(~  fread(file.path(work_dir, .x)) ) %>%
  rbindlist %>%
  {.[order(FactorName, date)][
    , `:=`(vol= shift(roll_sd(Return, 252, exp((1:252)/84), center = FALSE)), 
           vol_uncond=sd(Return))
    , by=FactorName][, 
                     `:=`(Return=Return,ret=Return/vol_uncond, ret_z=Return/vol)
                     ][, .(date,FactorName, Return, ret, ret_z)]} %>%
  na.omit


stylefactors <- c("Dividend Yield", "Earnings Yield",
                  "Growth", "Market Intercept",
                  "Market Sensitivity",                                             
                  "Medium-Term Momentum", "MidCap", "Profitability",
                  "Short-Term Momentum", "Size", "Value", "Volatility")
FRET[FactorName %in% stylefactors & 
       date > '1999-01-04' & 
       date < '2020-08-01'
     ][
       , .(`vol (annualized)`=round(sqrt(252)*sd(Return),1)), by=FactorName
       ][order(`vol (annualized)`)] %>% 
  xtable(digits=c(0,0,1),
         caption='Factor Realized Volatility, January 1999-July 2020') %>%
  print(include.rownames=FALSE)

p_qqplot <- FRET[FactorName %in% stylefactors] %>% 
  ggplot(aes(sample = ret_z)) + 
  stat_qq(alpha=.3, size=.2) + 
  stat_qq_line(color='blue', size=.3) +
  theme_bw() + 
  facet_wrap(~ FactorName)

devEval(c("pdf", "eps"), name=file.path(work_dir, '../qqplots_joint'),
        width=7, height=5, {print(p_qqplot)}) 

alpha_summary_by_factor <- seq(from=2, to=3, length=11) %>%
  map(~ {
    rbind(
      FRET[
      , .(type='conditional', side='right', x_min=.x, 
          alpha = alpha_estimate(ret_z, .x, 'right'), n_obs=sum((ret_z)>.x)) 
      , by=FactorName],
      FRET[
        , .(type='unconditional', side='right', x_min=.x, 
            alpha = alpha_estimate(ret, .x, 'right'), n_obs=sum((ret)>.x)) 
        , by=FactorName],
      FRET[
        , .(type='conditional', side='left', x_min=.x, 
            alpha = alpha_estimate(ret_z, .x, 'left'), n_obs=sum((-ret_z) >.x)) 
        , by=FactorName],
      FRET[
        , .(type='unconditional', side='left', x_min=.x, 
            alpha = alpha_estimate(ret, .x, 'left'), n_obs=sum((-ret)>.x)) 
        , by=FactorName]
    )
  }) %>% 
  rbindlist %>%
  na.omit %>% 
  { .[, `:=`(std.err.=  1.96*(alpha-1)/sqrt(n_obs))
      ][
        , .(type, side, FactorName, x_min, n_obs, alpha, std.err.)
        ]
  }
  
alpha_subset <- copy(alpha_summary_by_factor)[FactorName %in% stylefactors & type=='unconditional' & x_min==3] %>%
  select(-x_min, -type,-n_obs) %>%
  arrange(side, FactorName)

# rearrange levels and prints
p_alphascatter <- dcast(as.data.table(alpha_subset), FactorName ~ side, value.var = 'alpha') %>%
  ggplot(aes(x=left, y=right, label=FactorName)) +
  geom_abline(intercept = 0, slope = 1, linetype='dashed', color='red') +
  geom_hline(yintercept = 3, linetype='dotted', color='blue') +
  geom_vline(xintercept = 3, linetype='dotted', color='blue') +
  geom_label_repel(box.padding   = 0.35,  point.padding = 0.5, size=2) + 
  xlim(0, 8) +
  ylim(0, 8) +
  xlab('left tail') +
  ylab('right tail') +
  # scale_x_continuous(breaks = 1) +
  # scale_y_continuous(breaks = 1) +
  geom_point() +
  theme_bw() 
devEval(c("pdf", "eps"), name=file.path(work_dir, 'alphas_scatter_joint'),
        width=7, height=7, {print(p_alphascatter)}) 


tmp <- cbind(
  alpha_subset %>% 
    filter(side=='left') %>% 
    mutate(`alpha (left)`=paste0(round(alpha,1),' +/- ',round(std.err.,1))) %>% 
    select(-std.err.,-side,-alpha), 
  alpha_subset %>% 
    filter(side=='right') %>% 
    mutate(`alpha (right)`=paste0(round(alpha,1),' +/- ',round(std.err.,1))) %>%
    select(-std.err., -FactorName,-side,-alpha))
 
tmp %>% 
  xtable(caption='label{fig:factors_alphas}Factor tail exponents') %>%
  print(include.rownames=FALSE)

alpha_summary_by_factor[type=='unconditional'] %>%
  ggplot(aes(x=x_min, y=alpha, group=side, linetype=side)) +
  geom_line() +
  facet_wrap(~ FactorName) +
  theme_bw()

alpha_summary_by_factor_uncond <- alpha_summary_by_factor[
  x_min==max(x_min) & type=='unconditional'
  ][ , .(FactorName, side, alpha, alpha_lower, alpha_upper)]

dcast(alpha_summary_by_factor_uncond, FactorName ~ side, value.var = 'alpha')
FRET[FactorName %in% style_names & date < ('2020-01-01') & date >= ('2000-01-01')][, .(`historical %vol (annualized)`=sd(Return)*sqrt(252)), by=FactorName]   

 alpha_summary_by_factor_uncond %>%
  xtable(digits=c(0,0,1,1,1)) %>%
  print(include.rownames=FALSE)

