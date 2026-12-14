#!/usr/bin/env Rscript
# analysis.R - bat buoc dung R (theo P3 Pandove 2021: Spark tinh toan, R thong ke)
# Doc metrics.csv do Spark xuat ra: split, model, user_id, ndcg
args <- commandArgs(trailingOnly = TRUE)
metrics_path <- if (length(args) >= 1) args[1] else "/content/hdfs/gold/metrics.csv"
out_dir <- if (length(args) >= 2) args[2] else dirname(metrics_path)
dir.create(file.path(out_dir, "figures"), recursive = TRUE, showWarnings = FALSE)

df <- read.csv(metrics_path, stringsAsFactors = FALSE)
needed <- c("split", "model", "user_id", "ndcg")
stopifnot(all(needed %in% names(df)))
cat("Rows:", nrow(df), "| splits:", paste(unique(df$split), collapse = ", "), "\n")

sub <- df[df$model %in% c("MostPopular", "ALS"), ]
wide <- reshape(sub, idvar = c("split", "user_id"), timevar = "model", direction = "wide")

summ <- do.call(rbind, lapply(split(wide, wide$split), function(s) {
  cols <- c("ndcg.MostPopular", "ndcg.ALS")
  s <- s[complete.cases(s[, cols]), ]
  if (nrow(s) < 2) {
    return(data.frame(split = unique(s$split), n_users = nrow(s),
                      mean_pop = NA, mean_als = NA, wilcox_V = NA,
                      wilcox_p = NA, spearman_rho = NA))
  }
  wt <- wilcox.test(s[["ndcg.ALS"]], s[["ndcg.MostPopular"]],
                    paired = TRUE, exact = FALSE)
  data.frame(split = unique(s$split), n_users = nrow(s),
             mean_pop = mean(s[["ndcg.MostPopular"]]),
             mean_als = mean(s[["ndcg.ALS"]]),
             wilcox_V = unname(wt$statistic),
             wilcox_p = wt$p.value,
             spearman_rho = cor(s[["ndcg.ALS"]], s[["ndcg.MostPopular"]],
                                method = "spearman"))
}))
rownames(summ) <- NULL
write.csv(summ, file.path(out_dir, "wilcoxon_summary.csv"), row.names = FALSE)
print(summ)

if (requireNamespace("ggplot2", quietly = TRUE)) {
  library(ggplot2)
  p <- ggplot(df, aes(x = model, y = ndcg, fill = model)) +
    geom_boxplot(alpha = 0.7) +
    facet_wrap(~ split) +
    theme_minimal() +
    labs(title = "NDCG@10 theo split va mo hinh", x = "Mo hinh", y = "NDCG@10")
  ggsave(file.path(out_dir, "figures", "ndcg_by_split.png"), p,
         width = 9, height = 5, dpi = 150)
  cat("Saved:", file.path(out_dir, "figures", "ndcg_by_split.png"), "\n")
} else {
  cat("ggplot2 khong san co - bo qua anh, van co wilcoxon_summary.csv\n")
}
