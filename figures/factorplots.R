library(tidyverse) 
library(magrittr)
library(zeallot)
library(lubridate) 
library(glue)
library(data.table)
library(tidyr)
library(xtable)
library(forcats)
library(corrplot)
library(roll)
library(readr)
library(tidyr)

shortint_read <- function(){
  tmp <- read_csv(file.path(dir_plot,'CIG_revised.csv')) %>%
    mutate(Date=mdy(date), sint=(sint/lag(sint)-1)*100, hfnd=hfnd/lag(hfnd)-1) %>%
    rename(`Short Interest`=sint, `13F`=hfnd) %>%
    select(-crwd,-date) %>%
    na.omit %>%
    pivot_longer(-Date, names_to='Factor', values_to='Return') %>% 
    select(Factor, Return, Date) %>%
    rename(FactorName=Factor) %>% 
    as.data.table
  # there are duplicates early on
  tmp[Date > as.Date('2007-01-08')
      ][
        , Return:=Return-mean(Return), by=FactorName
        ]
}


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

stylefactors <- c('Dividend Yield','Earnings Yield','Exchange Rate Sensitivity','Growth','Leverage','Liquidity','Market Intercept','Market Sensitivity',
           'Medium-Term Momentum','MidCap','Profitability','Short-Term Momentum','Size','Value','Volatility','Exchange Rate Sensitivity')

dir_data <- '~/Google Drive/Dropbox/latex/factordata/'
dir_plot <- '~/Google Drive/Dropbox/latex/APC_wiley/figures'
X <- dir_data %>% 
  dir(full.names = TRUE) %>% 
  map(fread) %>% 
  rbindlist 
X <- X[, `:=`(Return=Return/100, Date=as.Date(date))][, `:=`(date=NULL)][FactorName %in% stylefactors]
Xint <- shortint_read() 
X <- rbind(X, Xint)
X <- X[order(FactorName, Date)][, `cumulative return`:=cumsum(Return), by=FactorName] 
X2 <- split(X, X$FactorName)
for (Y in X2){
  fname <- Y$FactorName[1]
  if (fname=='Market Sensitivity') fname <- 'Beta'
  pdf(file.path(dir_plot, glue("{fname}_ts.pdf")), height=8, width=12)
  p <- Y %>% ggplot(aes(x=Date,y=`cumulative return`)) + 
    geom_line(color='blue') +
    theme_bw()
  print(p)
  dev.off()
} 
X_wide <- dcast(X, Date ~ FactorName, value.var = 'Return')
X_wide_mat <- as.matrix(copy(X_wide)[, Date:=NULL])
CORR <-  roll_cor(X_wide_mat, width=252, weight=exp((1:252)/252), center = FALSE)
dimnames(CORR)[[3]] <- as.character(X_wide$Date)
CORR <- CORR[,,dimnames(CORR)[[3]] < '2020-01-01' & dimnames(CORR)[[3]] >= '2010-01-01' ]
n_max <- dim(CORR)[[3]]
Y <- CORR[,,1]*0
for (i in 1:n_max) Y <- Y+CORR[, , i]
Y <- Y/n_max  
factor_subset <- c("Dividend Yield","Earnings Yield","Growth",
                   "Market Intercept","Market Sensitivity",       
                   "Medium-Term Momentum","Profitability",
                   "Short-Term Momentum",
                   "Size","Value","Volatility")
Y <- Y[factor_subset, factor_subset]
pdf(file.path(dir_plot, 'stylecorrelations.pdf'), height=10, width=10) 
corrplot(Y, method = "ellipse" ,order = "hclust") 
dev.off()

