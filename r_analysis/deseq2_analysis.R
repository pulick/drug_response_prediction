.libPaths()
.libPaths("C:/Users/abrup/AppData/Local/R/win-library/4.4")
if (!require("BiocManager", quietly=TRUE))
    install.packages("BiocManager")

BiocManager::install("DESeq2", force = TRUE, ask = FALSE, update = FALSE)

library(DESeq2)

print("hello")
