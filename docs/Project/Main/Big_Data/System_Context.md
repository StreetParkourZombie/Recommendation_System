# Big Data Project System Context

## Project Overview

Reuse existing `Recomendation_System` project (MovieLens ml-25m + Spark + audit/baseline). Big Data report focuses on big data architecture + Spark/R deployment instead of measurement/evaluation.

## Current Status (2026-12-16)

### Dataset

- **MovieLens ml-25m**: 25,000,095 ratings, 678 MB raw CSV
- **Location**: `D:/recsys_data/raw/ml-25m/ratings.csv`
- **On Colab**: Download from GroupLens

### Architecture Simulation (Based on Paper P10)

| P10 Layer                | Colab Simulation                                    |
| ------------------------ | --------------------------------------------------- |
| HDFS raw/curated/gold    | `/content/hdfs/{raw,curated,gold}/` Parquet files |
| YARN + Spark cluster     | `SparkSession.builder.master("local[*]")`         |
| Pig/Hive/Mahout batch    | Spark SQL + DataFrame (noted as "replacement")      |
| Spark MLlib ALS + TF-IDF | `pyspark.ml.recommendation.ALS`                   |
| Flask REST + monitoring  | Notebook cell reading `metrics.json`              |

### Code Structure

```
src/audit/
├── als_rec.py           # ALS recommendation model
├── itemknn.py          # ItemKNN collaborative filtering
├── metrics.py          # Ranking metrics (NDCG, precision, recall)
├── popularity.py       # Most popular baseline
├── splits.py           # Data splitting strategies
├── leakage.py          # Data leakage detection
└── sasrec.py           # SASRec sequential model
```

### Notebooks

- `colab_simulated_pipeline.ipynb`: 14-cell pipeline simulation (HDFS → Spark → metrics)
- Smoke-tested with PySpark 4.2 on 100,001 lines of ml-25m

### R Integration

- **analysis.R**: Wilcoxon paired test + Spearman correlation + ggplot2
- **Workflow**: Spark export `metrics.csv` → R statistical analysis
- **Colab**: `apt-get install r-base r-cran-ggplot2` + `Rscript analysis.R`

### Research Papers (5 selected)

1. **P3**: Spark + R integration for statistical analysis
2. **P8**: Big Data + recommendation systems survey (4V context)
3. **P10**: Architecture reference (HDFS + Spark + MLlib + serving)
4. **P11**: Evaluation metrics and training time analysis
5. **P14**: Pipeline/split methodology (replaces P9)

### Google Drive Connection

- **Connected**: alphazeroxteam@gmail.com
- **Scopes**: Google Drive API access
- **Use case**: Share artifacts, track progress, store results

### Dependencies

- PySpark 4.x (local Windows + Colab)
- R with ggplot2 (Colab installation)
- Python 3.11+ with NumPy, pandas

### Constraints

- **Cluster**: Not required, simulate architecture on Colab
- **Report structure**: Follows IEEE format, 5 reference papers
- **Running environment**: Google Colab (required by instructor)

### Next Actions

1. Refine colab_simulated_pipeline.ipynb for full ml-25m dataset
2. Complete analysis.R integration
3. Generate report chapters C1-C5
4. Prepare appendix with configuration, commands, hash manifests

### Known Issues

- R not installed on local Windows machine (Colab only)
- Need to update ALS parameter naming for Spark 4.x (`userIdCol` → `userCol`)
- Join column ambiguity in popularity model (fixed with `rel.select("userId")`)

## Project Overview

Reuse existing `Recomendation_System` project (MovieLens ml-25m + Spark + audit/baseline). Big Data report focuses on big data architecture + Spark/R deployment instead of measurement/evaluation.

## Current Status (2026-12-16)

### Dataset

- **MovieLens ml-25m**: 25,000,095 ratings, 678 MB raw CSV
- **Location**: `D:/recsys_data/raw/ml-25m/ratings.csv`
- **On Colab**: Download from GroupLens

### Architecture Simulation (Based on Paper P10)

| P10 Layer                | Colab Simulation                                    |
| ------------------------ | --------------------------------------------------- |
| HDFS raw/curated/gold    | `/content/hdfs/{raw,curated,gold}/` Parquet files |
| YARN + Spark cluster     | `SparkSession.builder.master("local[*]")`         |
| Pig/Hive/Mahout batch    | Spark SQL + DataFrame (noted as "replacement")      |
| Spark MLlib ALS + TF-IDF | `pyspark.ml.recommendation.ALS`                   |
| Flask REST + monitoring  | Notebook cell reading `metrics.json`              |

### Code Structure

```
src/audit/
├── als_rec.py           # ALS recommendation model
├── itemknn.py          # ItemKNN collaborative filtering
├── metrics.py          # Ranking metrics (NDCG, precision, recall)
├── popularity.py       # Most popular baseline
├── splits.py           # Data splitting strategies
├── leakage.py          # Data leakage detection
└── sasrec.py           # SASRec sequential model
```

### Notebooks

- `colab_simulated_pipeline.ipynb`: 14-cell pipeline simulation (HDFS → Spark → metrics)
- Smoke-tested with PySpark 4.2 on 100,001 lines of ml-25m

### R Integration

- **analysis.R**: Wilcoxon paired test + Spearman correlation + ggplot2
- **Workflow**: Spark export `metrics.csv` → R statistical analysis
- **Colab**: `apt-get install r-base r-cran-ggplot2` + `Rscript analysis.R`

### Research Papers (5 selected)

1. **P3**: Spark + R integration for statistical analysis
2. **P8**: Big Data + recommendation systems survey (4V context)
3. **P10**: Architecture reference (HDFS + Spark + MLlib + serving)
4. **P11**: Evaluation metrics and training time analysis
5. **P14**: Pipeline/split methodology (replaces P9)

### Google Drive Connection

- **Connected**: alphazeroxteam@gmail.com
- **Scopes**: Google Drive API access
- **Use case**: Share artifacts, track progress, store results

### Dependencies

- PySpark 4.x (local Windows + Colab)
- R with ggplot2 (Colab installation)
- Python 3.11+ with NumPy, pandas

### Constraints

- **Cluster**: Not required, simulate architecture on Colab
- **Report structure**: Follows IEEE format, 5 reference papers
- **Running environment**: Google Colab (required by instructor)

### Next Actions

1. Refine colab_simulated_pipeline.ipynb for full ml-25m dataset
2. Complete analysis.R integration
3. Generate report chapters C1-C5
4. Prepare appendix with configuration, commands, hash manifests

### Known Issues

- R not installed on local Windows machine (Colab only)
- Need to update ALS parameter naming for Spark 4.x (`userIdCol` → `userCol`)
- Join column ambiguity in popularity model (fixed with `rel.select("userId")`)
