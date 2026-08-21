library(zeallot)
library(tidyverse)  
library(data.table)
library(lubridate)
library(alphavantager)
library(glue) 
library(magrittr)
library(xtable)
A <- read.csv('~/Google Drive/Dropbox/latex/Portfolio Management for Fundamental Investors/figures/SYF.csv') %>%
  select(Date, Adj.Close) %>%
  mutate(SYF=c(NA,exp(diff(log(Adj.Close)))-1)) %>%
  select(-Adj.Close)
B <- read.csv('~/Google Drive/Dropbox/latex/Portfolio Management for Fundamental Investors/figures/SPY.csv') %>%
  select(Date, Adj.Close) %>%
  mutate(SPX=c(NA,exp(diff(log(Adj.Close)))-1)) %>%
  select(-Adj.Close)

DF <- merge(A, B, by='Date',all=F) %>% na.omit %>% as.data.table
DF[, Date:=as.Date(as.character(Date))]
DF[, yr:=year(Date)]
p <- DF[Date >= as.Date('2019-03-03') & Date <= as.Date('2020-03-02')] %>% 
  ggplot(aes(x=SPX, y=SYF)) +
  geom_point(color='black') +
  geom_smooth(method='lm', se = F) +
  theme_bw()  
# 
# pdf('~/Google Drive/Dropbox/latex/Portfolio Management for Fundamental Investors/figures/SYFreg.pdf', width=10, height=7)
# print(p)
# dev.off()

x <- lm(SYF ~ SPX, DF[yr == 2018]) %>% summary %$% coefficients
alpha <- x[1,1]*252*100
sd_alpha <- x[1,2]*252*100
alpha - 2*sd_alpha
alpha + 2*sd_alpha
beta <- x[2,1]
sd_beta <- x[2,2] 
beta - 2*sd_beta
beta + 2*sd_beta

split(DF, DF$yr) %>% 
  map(~{
    tmp <- lm(SYF ~ SPX, .x)$coefficients
    data.frame(year=.x$yr[1],alpha=tmp[1]*252*100, beta=tmp[2])
    }) %>%
  rbindlist %>%
  xtable(caption='xx', digits=c(0,0,0,2)) %>%
  print(include.rownames=F)
  

#------

av_api_key("A2G5PAGTZTLYTLWR")
tickers <- c('SYF', 'WMT', 'SPY')
get_stock_return <- function(ticker)
  glue('https://www.alphavantage.co/query?function=TIME_SERIES_DAILY_ADJUSTED&symbol={ticker}&outputsize=full&apikey=A2G5PAGTZTLYTLWR&datatype=csv') %>% 
  read_csv %>%
  select(timestamp, adjusted_close) %>%
  mutate(adjusted_close=dplyr::lag(adjusted_close)/adjusted_close - 1) %>% 
  set_names(c('Date', ticker))
DF <- tickers %>% map(get_stock_return)
DF2 <- reduce(DF, inner_join) %>%
  mutate(Year = year(Date))
lm_results <- DF2 %>%
  split(., .$Year) %>%
  map(~ list(
    Year = .x$Year[1],
    SYF  = summary(lm(SYF ~ SPY, data=.x)),
    WMT = summary(lm(WMT ~ SPY, data=.x))))  
SYF_data <-
  lm_results %>% 
  map(~ data.frame(.x$SYF$coefficients[, 'Estimate'])) %>%
  {do.call(cbind, .)} %>% 
  set_names(names(lm_results)) %>%
  set_rownames(c('alpha', 'beta'))
WMT_data <-
  lm_results %>% 
  map(~ data.frame(.x$WMT$coefficients[, 'Estimate'])) %>%
  {do.call(cbind, .)} %>% 
  set_names(names(lm_results)) %>%
  set_rownames(c('alpha', 'beta'))

DF3 <- melt(as.data.table(DF2), 
            id.vars='Date', 
            measure.vars = c('SYF', 'WMT'),
            variable.name='security',
            value.name='return')
DF3 <- merge(DF3, as.data.table(DF2)[, .(Date, SPY)],
             by='Date', all.x=TRUE)

p <- DF3[year(Date) %in% c(2018,2019)] %>%
  na.omit %>%
  ggplot() +
  geom_point(aes(x=SPY, y=return), alpha=.4, size=.8) +
  geom_smooth(aes(x=SPY, y=return), method='lm', se=FALSE, size=.5) +
  theme_bw() +
  facet_grid(~ security)
        

pdf('~/Google Drive/Dropbox/latex/Portfolio Management for Fundamental Investors/figures/SYFreg.pdf', width=10, height=5)
print(p)
dev.off()


