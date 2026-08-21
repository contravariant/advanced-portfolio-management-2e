library(tidyverse) 
library(magrittr)
library(zeallot)
library(lubridate) 
library(glue)
library(roll) 
library(data.table)
library(xtable) 
library(ggcorrplot)
library(readr)
library(tidyr)

dates <- seq(from=as.Date('2007-01-01'), to=as.Date('2018-01-01'), by=1)
basedir <- '~/Google Drive/Dropbox/latex/APC_wiley/figures'
dir_data <- '~/Google Drive/Dropbox/latex/factordata/'

fac_read <- function(dte){ 
  cat(as.character(dte),'\n')
  yr <- year(dte) 
  mt <- month(dte) 
  dy <- day(dte)
  mt <- sprintf('%02i', mt)
  dy <- sprintf('%02i', dy)
  file_name <- glue('AXUS4-MH.{yr}{mt}{dy}.ret')
  path_root <- file.path('~/Google Drive/Axioma AXUS4', yr, mt, file_name)
  if (file.exists(path_root)){ 
    X <- fread(path_root, skip=5, sep='|', data.table = F) %>% 
      rename(Factor = '#Columns: FactorName') %>% 
      select(Factor, Return) %>% 
      mutate(Date=dte) %>%
      as_tibble()
  } else {
    X <- NULL
  }
  X
}

shortint_read <- function(){
  tmp <- read_csv(file.path(basedir,'CIG_revised.csv')) %>%
    mutate(Date=mdy(date), sint=(sint/lag(sint)-1)*100, hfnd=hfnd/lag(hfnd)-1) %>%
    rename(`Short Interest`=sint, `13F`=hfnd) %>%
    select(-crwd,-date) %>%
    na.omit %>%
    pivot_longer(-Date, names_to='Factor', values_to='Return') %>% 
    select(Factor, Return, Date) %>%
    rename(FactorName=Factor) %>% 
    as.data.table
  tmp
}


# X <- dates %>% 
#   map_df(fac_read) 
# fwrite(X, '~/Google Drive/Dropbox/latex/Portfolio Management for Fundamental Investors (1)/factorreturns.csv')


plot_ts <- function(df){
  p <- df %>%
    dplyr::mutate(`Cumulative Return (%)`=(cumprod(1+Return/100)-1)*100, Date=as.Date(Date)) %>%
    ggplot(aes(x=Date, y=`Cumulative Return (%)`)) +
    geom_line(color='blue') +
    # ggtitle((df$Factor[1])) +
    theme_bw() 
  print(p)
}
plot_hist2 <- function(df){
  df$sd <- lag(roll_sd(df$Return, 63))
  df2 <- df %>% 
    mutate(Date=as.Date(Date), ret_z = Return/sd) %>%
    na.omit
    tmp <- df2 %$% qqnorm(ret_z, plot.it = FALSE)  
    df3 <- tibble(`Theoretical Quantiles`=tmp$x, `Sample Quantiles`=tmp$y)
    p <- df3 %>% ggplot(aes(x=`Theoretical Quantiles`, y=`Sample Quantiles`)) +
      geom_point(size=.5, color='blue', alpha=.5) +
      geom_abline(intercept = 0, slope = 1, color='red') +
      theme_bw() 
    print(p)
}


max_date <- as.Date('2016-12-31')
 
X <- dir_data %>% 
  dir(full.names = TRUE) %>% 
  map(fread) %>% 
  rbindlist 
X <- X[, `:=`(Return=Return/100, Date=as.Date(date))][, `:=`(date=NULL)][FactorName %in% stylefactors]
# X <- X[order(FactorName, Date)][, `cumulative return`:=cumsum(Return), by=FactorName] 
Xint <- shortint_read() 
X <- rbind(X, Xint)
 
tmp <- X %>%
  filter(Factor %in% c("Market Intercept", "13F", "Short Interest")) %$%
  tapply(Return, list(Date, Factor),mean) %>%
  na.omit
tmp[, 'Short Interest'] <- lm.fit(tmp[, 'Market Intercept', drop=FALSE], tmp[, 'Short Interest'])$residuals
tmp[, '13F'] <- lm.fit(tmp[, c('Market Intercept', 'Short Interest')], tmp[, '13F'])$residuals

tmp2 <- tmp[, c('Short Interest','13F')] %>% 
  {reshape2::melt(.)} %>% 
  set_names(c('Date', 'Factor', 'Return')) %>%
  select(Factor, Return, Date) %>%
  mutate(Date=as.Date(Date))
X %<>% 
  filter(!(Factor %in% c("Short Interest", "13F"))) %>%
  rbind(tmp2)
tmp <-  X %>% 
   group_by(Date) %>%
   summarize(N=n()) %>%
  arrange(desc(N))
valid_dates <- tmp %>% filter(N==max(N)) %>% select(Date)
X <- inner_join(X, valid_dates)

# pdf(file.path(basedir, 'figures', "allfactors_ts.pdf"), height=10, width=15)
X %>% 
  filter(Date >= '2008-09-01', Date <= '2009-01-01') %>%
  arrange(Factor, Date) %>%
  group_by(Factor) %>%
  dplyr::mutate(`Value`=(cumprod(1+Return/100)), Date=as.Date(Date)) %>%
  ungroup() %>%
  ggplot(aes(x=Date, y=`Value`, color=Factor, group=Factor)) +
  scale_y_continuous(trans='log10') +
  geom_line() +
  theme_bw()
# dev.off()



factor_summary <- X %>%
  filter(Date > '2010-01-01') %>%
  group_by(Factor) %>%
  mutate(vol=lag(roll_sd(Return, 63)), Return_z=Return/vol) %>%
  ungroup() %>%
  na.omit() %>%
  group_by(Factor) %>%
  dplyr::summarize(mu=mean(Return)*252, 
                   sigma=sd(Return)*sqrt(252), 
                   sharpe=mu/sigma, 
                   sharpe_z=mean(Return_z)*sqrt(252)) %>%
  ungroup %>%
  arrange(desc(abs(mu)))

 
pdf(file.path(basedir, 'figures', "allfactors_cor.pdf"), height=20, width=20)
fread(file.path(basedir, 'factorreturns.csv'), data.table = F) %>%
   # filter(Date > '2015-01-01') %>%
  # filter(Factor %in% head(factor_summary$Factor, 6)) %>%
  mutate(Factor=ifelse(Factor=='Market Intercept', 'Market', Factor)) %>%
  group_by(Factor) %>%
  mutate(vol=lag(roll_sd(Return, 63)), Return_z=Return/vol) %>%
  ungroup() %>%
  na.omit() %$%
  tapply(Return_z, list(Date, Factor), mean) %>%
  cor %>% 
  ggcorrplot( lab = FALSE, type = "full",hc.order = TRUE, tl.srt = 90) 
  # theme(legend.position = "none")
dev.off()
 
# pdf(file.path(basedir, 'figures', "stylefactors_cor.pdf"), height=7, width=7)
tmp <- X %>% 
  mutate(Factor=ifelse(Factor=='Market Intercept', 'Market', Factor)) %>%
  mutate(Factor=factor(Factor, levels=c( "13F", "Growth", "Medium-Term Momentum", 
                                         "Dividend Yield",
                                         "Short Interest", "Earnings Yield", 
                                         "Profitability", "Value", "Size", 
                                         "Volatility", "Market", "Market Sensitivity"
  ))) %>%
  group_by(Factor) %>%
  # summarize(n())
  mutate(vol=lag(roll_sd(Return, 63)), Return_z=Return/vol) %>%
  # mutate(vol=1, Return_z=Return/vol) %>%
  ungroup() %>%
  na.omit() %$%
  tapply(Return_z, list(Date, Factor), mean) %>%
  na.omit %>%
  cor 
  ggcorrplot( (tmp), lab = F, type = "full",hc.order = F, tl.srt = 90)
  tmp %>%
  {mean(abs(.[upper.tri(.)]))} %>% 
  round(2)
dev.off()

X %>% 
  {split(., .$Factor)} %>%
  map(~ {
    fname <- file.path(basedir, 'figures', paste0(.x$Factor[1], "_ts.pdf"))
    pdf(fname, height=7, width=7)
    plot_ts(.x)
    dev.off()
  })

pdf(file.path(basedir, 'figures', "stylefactors_2008_ts.pdf"), height=7, width=7)
X %>% 
  mutate(Factor=ifelse(Factor=='Market Intercept', 'Market', Factor)) %>%
  filter(!(Factor %in% c('Market', 'Growth'))) %>%
  filter(Date >= as.Date('2008-09-01'), Date <= as.Date('2008-11-30')) %>%
  mutate(Date = as.Date(Date)) %>%
  mutate(Factor=factor(Factor, levels=c(
    "13F",   "Medium-Term Momentum", 
    "Dividend Yield",
    "Short Interest", "Earnings Yield", 
    "Profitability", "Value", "Size", 
    "Volatility",  "Market Sensitivity"
  ))) %>%
  group_by(Factor) %>%
  mutate(vol=sd(Return), Return=cumprod(1+Return/100)) %>%
  ungroup() %>% 
  ggplot(aes(x=Date,y=Return, group=Factor, color=Factor)) +
      geom_line() +
  scale_y_continuous(trans = 'log10') +
  theme_bw()  + 
  theme(legend.position="bottom")
dev.off()

pdf(file.path(basedir, 'figures', "stylefactors_2008_cor.pdf"), height=7, width=7)
tmp <- X %>%
  filter(Date >= '2008-09-01', Date <= '2008-11-30') %>% 
  mutate(Factor=ifelse(Factor=='Market Intercept', 'Market', Factor)) %>%
  mutate(Factor=factor(Factor, levels=c( "13F", "Growth", "Medium-Term Momentum", 
                                         "Dividend Yield",
                                         "Short Interest", "Earnings Yield", 
                                         "Profitability", "Value", "Size", 
                                         "Volatility", "Market", "Market Sensitivity"
                                        ))) %>%
  na.omit() %$%
  tapply(Return, list(Date, Factor), mean) %>%
  na.omit %>%
  cor 
  ggcorrplot(tmp, lab = F, type = "full",hc.order = FALSE, tl.srt = 90) 
  tmp %>%
  {mean(abs(.[upper.tri(.)]))} %>% 
  round(2)
dev.off()

# - performance summary
X %>%
  filter(Date > '2010-01-01') %>%
  filter(Factor %in% factor_summary$Factor[2:6]) %>%
  group_by(Factor) %>%
  mutate(Date=as.Date(Date), vol=lag(roll_sd(Return, 63)), Return_z=Return/vol*sign(sum(Return))) %>%
  ungroup() %>%
  na.omit %>%
  group_by(Date) %>%
  summarize(port_fac = mean(Return_z)) %>%
  ungroup() %T>%
  {print(mean(.$port_fac)/sd(.$port_fac)*sqrt(252))} %>%
  mutate(port_fac_cum=cumsum(port_fac)) %>%
  ggplot(aes(x=Date, y=port_fac_cum)) + 
  geom_line() +
  theme_bw()
