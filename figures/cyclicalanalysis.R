library(data.table)
library(lubridate)
library(purrr)  
library(magrittr)
library(ggplot2)
library(dplyr)
library(ggrepel)  
library(corrplot)
library(tidyr)


dir_factor <- '~/Google Drive/Dropbox/latex/Portfolio Management for Fundamental Investors/figures/factordata/'
dir_econ <- '~/Google Drive/Dropbox/latex/Portfolio Management for Fundamental Investors/figures/econdata/'
dir_plot <- '~/Google Drive/Dropbox/latex/Portfolio Management for Fundamental Investors/figures'
rets_factors <- dir(dir_factor, full.names = TRUE) %>%
  map(~ fread(.x)) %>%
  rbindlist

# cyclical defensives
# Cyclicals
# • Consumer Discretionary 
# • Financials 
# • Materials
# • Industrials 
# • Information Technology
# Defensives
# • Consumer Staples 
# • Healthcare 
# • Utilities
# • Energy
# • Telecommunication Services
cycdef <- list(
  cyclical=c('Air Freight & Logistics','Airlines','Auto Components','Automobiles','Banks','Building Products',
             'Capital Markets','Chemicals','Commercial Services & Supplies','Communications Equipment',
             'Construction & Engineering','Construction Materials','Consumer Finance','Containers & Packaging',
             'Diversified Consumer Services','Diversified Financial Services','Diversified Telecommunication Services',
             'Electrical Equipment','Electronic Equipment, Instruments & Components', 
             'Equity Real Estate Investment Trusts (REITs)','Hotels, Restaurants & Leisure','Household Durables',
             'IT Services','Industrial Conglomerates','Insurance','Internet & Direct Marketing Retail',
             'Internet Software & Services','Leisure Products','Machinery','Marine','Media','Metals & Mining',
             'Mortgage Real Estate Investment Trusts (REITs)','Paper & Forest Products','Personal Products',
             'Real Estate Management & Development','Road & Rail','Semiconductors & Semiconductor Equipment',
             'Software','Specialty Retail','Technology Hardware, Storage & Peripherals',
             'Textiles, Apparel & Luxury Goods','Thrifts & Mortgage Finance','Tobacco',
             'Trading Companies & Distributors','Transportation Infrastructure'),
  defensive=c('Beverages','Biotechnology','Distributors','Electric Utilities','Energy Equipment & Services',
              'Food & Staples Retailing','Food Products','Gas Utilities',
              'Health Care Equipment & Supplies','Health Care Providers & Services',
              'Health Care Technology','Household Products', 'Independent Power and Renewable Electricity Producers',
              'Life Sciences Tools & Services','Multi-Utilities','Multiline Retail','Oil, Gas & Consumable Fuels',
              'Pharmaceuticals','Professional Services','Water Utilities','Wireless Telecommunication Services'),
  style=c('Dividend Yield','Earnings Yield','Exchange Rate Sensitivity','Growth','Leverage','Liquidity','Market Intercept','Market Sensitivity',
          'Medium-Term Momentum','MidCap','Profitability','Short-Term Momentum','Size','Value','Volatility','Exchange Rate Sensitivity')
)
cycdef <- names(cycdef) %>% map(~ data.table(type=.x, FactorName=cycdef[[.x]])) %>% rbindlist
  
# 3-Month Treasury Constant Maturity Rate (DGS3MO)
# ICE BofA AAA US Corporate Index Option-Adjusted Spread (BAMLC0A1CAAA)
# 2-Year Treasury Constant Maturity Rate (DGS2)
# 10-Year Treasury Constant Maturity Minus 2-Year Treasury Constant Maturity (T10Y2Y)
# TED Spread (TEDRATE): Series is calculated as the spread between 3-Month LIBOR based on US dollars

rets_econ <- dir(dir_econ, full.names = TRUE) %>%
  map(~ {
    A <- fread(.x)
    A$FactorName <- names(A)[2]
    names(A) <- c('date', 'Return', 'FactorName')
    A[, .(FactorName, Return, date)]
  } ) %>%
  rbindlist
rets_econ[, Return:=as.numeric(Return)]
rets_econ2 <- copy(rets_econ)[, `:=`(FactorName = paste0('delta_',FactorName), 
                               Return = c(NA, diff(Return)))
                        , by=FactorName]
rets_econ <- rbind(rets_econ, rets_econ2)
rets_econ <- na.omit(rets_econ) 

A <- dcast( rbind(rets_factors, rets_econ), date ~ FactorName, value.var = 'Return')
A <- na.omit(A)
A_mat <- as.matrix(copy(A)[, date:=NULL])
stopifnot(all(unique(rets_econ$FactorName) %in% colnames(A_mat)))

A_cor <- cor(tail(A_mat, 252*2)) 

A_cor_econ <- A_cor[unique(rets_econ$FactorName), unique(rets_econ$FactorName)]

A_cor_facecon <- as.data.table(reshape2::melt(A_cor[unique(rets_factors$FactorName), unique(rets_econ$FactorName)]))[
  , `:=`(Var1=as.character(Var1), Var2=as.character(Var2))]
A_cor_facecon <- A_cor_facecon[Var1 != Var2,]
A_cor_facecon[, `:=`(type_macrofactor= ifelse(grepl('delta_', Var2), 'delta', 'raw'), 
                     macrofactor= sub('delta_', '', Var2))] 
A_cor_facecon <- merge(A_cor_facecon, cycdef, by.x='Var1', by.y='FactorName', all.x=TRUE)
# evaluate correlations
A_cor_facecon[, .(avgcor=mean((value))), keyby=.(macrofactor, type, type_macrofactor)]
# BAMLC0A1CAAA : delta
# DGS2: delta
# DGS3MO: delta
# T10Y2Y: delta
# TEDRATE: unclear (maybe both)
#--- INTERPRETATION
# BAMLC0A1CAAA : long defensive, short cyclicals (makes sense)
# DGS2 : long cyclical, short defensive (makes sense)
# DGS3MO : long cyclical, short defensive (same as DSG2 but weaker)
# T10Y2Y : long cyclical, short defensive (same)
# TEDRATE : long defensive, short cyclicals (makes sense)

copy(A_cor_facecon)[type_macrofactor=='delta' & type %in% c('cyclical', 'defensive')
              ][
                order(-abs(value))
                ][, .(Var1, macrofactor, type, value=round(value,2))][1:20]

# focus on style and deltas
dcast(A_cor_facecon[type_macrofactor=='delta' & type=='style'], Var1 ~ macrofactor, 
      value.var = 'value', fun.aggregate = function(x) round(mean(x),2))
dcast(A_cor_facecon[type_macrofactor=='delta' & type!='style'], Var1 ~ macrofactor, 
      value.var = 'value', fun.aggregate = function(x) round(mean(x),2))[order(BAMLC0A1CAAA)]
# T10Y2Y, DGS2, DGS3MO are positively correlated to market factors (mkt, beta, vol) 
# mtmo neg correlated to T10Y2Y
# divyld weakly correlated to all except TEDRATE. Growth negatively. Makes sense because growth has long-term debt
# BAMLC0A1CAAA: positively correlated to prof and stmo, neg to market factors

tmp <- A_cor_econ[grepl('delta_', row.names(A_cor_econ)), grepl('delta_', colnames(A_cor_econ))]
pdf(file.path(dir_plot, 'macrocors.pdf'), height=6, width=6.5)
corrplot(tmp, method='number',   order='hclust')
corrplot(tmp, method='number')
dev.off()
