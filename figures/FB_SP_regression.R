library(zeallot)
library(ggplot2)
library(dplyr)
A <- read.csv('~/Google Drive/Dropbox/latex/Portfolio Management for Fundamental Investors/figures/FB.csv') %>%
  select(Date, Adj.Close) %>%
  mutate(FB=c(NA,exp(diff(log(Adj.Close)))-1)) %>%
  select(-Adj.Close)
B <- read.csv('~/Google Drive/Dropbox/latex/Portfolio Management for Fundamental Investors/figures/SPY.csv') %>%
  select(Date, Adj.Close) %>%
  mutate(SPX=c(NA,exp(diff(log(Adj.Close)))-1)) %>%
  select(-Adj.Close)

DF <- merge(A, B, by='Date',all=F) %>% na.omit

p <- DF %>%
  ggplot(aes(x=SPX, y=FB)) +
  geom_point(color='black') +
  geom_smooth(method='lm', se = F) +
  theme_bw()  

pdf('~/Google Drive/Dropbox/latex/Portfolio Management for Fundamental Investors (1)/figures/FBreg.pdf', width=10, height=7)
print(p)
dev.off()
