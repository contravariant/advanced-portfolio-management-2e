library(tidyverse) 
library(magrittr)
library(zeallot)
library(lubridate) 
library(glue)
library(data.table)
library(tidyr)
library(xtable)
library(forcats)

dir_data <- '~/Google Drive/Dropbox/latex/APC_wiley/figures'

SYF <- read.csv(file.path(dir_data, 'SYF.csv'))  %>%
  select(Date, Adj.Close) %>%
  mutate(SYF=c(NA,exp(diff(log(Adj.Close)))-1), Date=as.character(Date)) %>%
  select(-Adj.Close) %>%
  filter(Date >= '2019-01-01' & Date < '2020-01-01')

SPY <- read.csv(file.path(dir_data, 'SPY.csv'))  %>%
  select(Date, Adj.Close) %>%
  mutate(SPY=c(NA,exp(diff(log(Adj.Close)))-1), Date=as.character(Date)) %>%
  select(-Adj.Close) %>%
  filter(Date >= '2019-01-01' & Date < '2020-01-01')

A <- merge(SYF, SPY, by='Date', all=F)
SYF_fit <- lm(SYF~SPY, A)
sd(SYF_fit$residuals)*100
sd(A$SPY)*100
