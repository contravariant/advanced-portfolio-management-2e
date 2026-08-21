library(alphavantager)
library(dplyr)
library(purrr)
library(broom)
library(data.table)
library(xtable)
av_api_key("A2G5PAGTZTLYTLWR")
print(av_api_key())
# av_get(symbol = "IBM", av_fun = "TIME_SERIES_INTRADAY", interval = "15min")
# av_get(symbol = "MSFT", av_fun = "TIME_SERIES_INTRADAY", interval = "15min", outputsize = "compact")
SPY <- av_get(symbol = "SPY", av_fun = "TIME_SERIES_DAILY_ADJUSTED", outputsize = "full")
SPY <- as.data.table(SPY)[, SPY:=c(NA, diff(log(adjusted_close)))][, .(timestamp, SPY)]
FB <- av_get(symbol = "FB", av_fun = "TIME_SERIES_DAILY_ADJUSTED", outputsize = "full")
FB <- as.data.table(FB)[, FB:=c(NA, diff(log(adjusted_close)))][, .(timestamp, FB)]
DT <- na.omit(SPY[FB, on='timestamp'])[, year:=substr(timestamp, 1, 4)]

OUT <- split(DT, DT$year) %>%
  map_df(~ {x <- tidy(summary(lm(FB ~ SPY, data=.x)))[, 1:3]; x$year=.x$year[1];x}) %>% 
  mutate(estimate=ifelse(term=='(Intercept)', estimate*252, estimate)) %>%
  mutate(std.error=ifelse(term=='(Intercept)', std.error*252, std.error)) 

OUT %>% filter(term=='(Intercept)')
OUT %>% filter(term=='SPY')
  
