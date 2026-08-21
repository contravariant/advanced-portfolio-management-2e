library(ggplot2)
library(data.table)
library(magrittr)
DF <- data.table(`% idiovar`=seq(from=0,to=100, length=1000))
DF[,`% loss`:=100*(1 - sqrt(`% idiovar`/100))]

p <- DF %>% ggplot(aes(x=`% idiovar`, y=`% loss`)) +
  geom_line(color='blue') +
  geom_vline(xintercept = 75, color='grey', linetype='dashed')+
  geom_hline(yintercept = 100*(1 - sqrt(.75)), color='grey', linetype='dashed')+
  theme_bw()

pdf('~/Google Drive/Dropbox/latex/APC_wiley/figures/sharpedecay.pdf', height=7, width=10)
print(p)
dev.off()
