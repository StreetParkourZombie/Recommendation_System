#!/usr/bin/env Rscript
# analysis.R — Spark xuất metrics.csv; R kiểm định cặp và vẽ NDCG.
args <- commandArgs(trailingOnly = TRUE)
metrics_path <- if (length(args) >= 1) args[1] else "/content/hdfs/gold/metrics.csv"
out_dir <- if (length(args) >= 2) args[2] else dirname(metrics_path)
dir.create(file.path(out_dir, "figures"), recursive = TRUE, showWarnings = FALSE)

df <- read.csv(metrics_path, stringsAsFactors = FALSE)
needed <- c("split", "model", "user_id", "ndcg")
if (!all(needed %in% names(df))) stop("metrics.csv thiếu cột: ", paste(setdiff(needed, names(df)), collapse = ", "))
sub <- df[df$model %in% c("MostPopular", "ALS"), ]
wide <- reshape(sub, idvar = c("split", "user_id"), timevar = "model", direction = "wide")

summ <- do.call(rbind, lapply(split(wide, wide$split), function(s) {
  cols <- c("ndcg.MostPopular", "ndcg.ALS")
  s <- s[complete.cases(s[, cols]), ]
  if (nrow(s) < 2) return(data.frame(split = unique(s$split), n_users = nrow(s), mean_pop = NA, mean_als = NA, wilcox_V = NA, wilcox_p = NA, spearman_rho = NA))
  wt <- wilcox.test(s[["ndcg.ALS"]], s[["ndcg.MostPopular"]], paired = TRUE, exact = FALSE)
  data.frame(split = unique(s$split), n_users = nrow(s), mean_pop = mean(s[["ndcg.MostPopular"]]), mean_als = mean(s[["ndcg.ALS"]]), wilcox_V = unname(wt$statistic), wilcox_p = wt$p.value, spearman_rho = cor(s[["ndcg.ALS"]], s[["ndcg.MostPopular"]], method = "spearman"))
}))
rownames(summ) <- NULL
write.csv(summ, file.path(out_dir, "wilcoxon_summary.csv"), row.names = FALSE)

if (!requireNamespace("ggplot2", quietly = TRUE)) stop("Thiếu ggplot2. Cài r-cran-ggplot2 rồi chạy lại; A4 cần PNG thật.")
library(ggplot2)
p <- ggplot(df, aes(x = model, y = ndcg, fill = model)) + geom_boxplot(alpha = 0.7) + facet_wrap(~split) + theme_minimal() + labs(title = "NDCG@10 theo split và mô hình", x = "Mô hình", y = "NDCG@10")
ggsave(file.path(out_dir, "figures", "ndcg_by_split.png"), p, width = 9, height = 5, dpi = 150)
cat("Saved R artifacts in:", out_dir, "\n")
