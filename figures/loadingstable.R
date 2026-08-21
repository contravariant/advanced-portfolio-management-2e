library(xtable) 
x <- c(
'MSFT',1,0, 0,0,1,0,
'RCI' ,0,1, 0,0,1,0,
'MGI' ,0,1, 0,0,1,0,
'T'   ,1,0, 0,0,1,0,
'AAPL',1,0, 0,0,1,0,
'GOOG',1,0, 0,0,1,0,
'TSLA',1,0, 1,0,0,0,
'SJR' ,0,1, 0,0,1,0,
'F'   ,0,1, 1,0,0,0,
'BBD' ,1,0, 1,0,0,0,
'GE'  ,1,0, 1,0,0,0,
'GS'  ,1,0, 0,1,0,0,
'MS'  ,1,0, 0,1,0,0,
'RY'  ,0,1, 0,1,0,0,
'TD'  ,0,1, 0,1,0,0,
'ATD' ,0,1, 0,1,0,1,
'L'   ,0,1, 0,1,0,1,
'WMT' ,0,1, 0,1,0,1)

A <- as.data.frame(matrix(x, ncol=7, byrow = T))
colnames(A) <- c('Ticker','USA', 'CANADA', 'Industrials', 'Financials', 'Technology', 'Consumer')
A <- with(A,A[order(Ticker, decreasing = F),])
print(xtable(A, caption='Country and industry loadings for a sample of US and Canadian companies.'), include.rownames=FALSE)
