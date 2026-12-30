#!/usr/bin/env Rscript
# analysis.R — R trên Dataproc; base graphics (không cần ggplot2 do VM không có outbound internet).
args <- commandArgs(trailingOnly = TRUE)
metrics_path <- if (length(args) >= 1) args[1] else "/tmp/runs/bigdata_gcp_001/metrics.csv"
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

png(file.path(out_dir, "figures", "ndcg_by_split.png"), width = 900, height = 500)
boxplot(ndcg ~ model + split, data = df,
        main = "NDCG@10 theo split và mô hình", xlab = "Mô hình / Split", ylab = "NDCG@10",
        col = c("#4C78A8", "#F58518"), las = 2)
dev.off()
cat("Saved R artifacts in:", out_dir, "\n")
