# Radar Big Data Analytics

![Hadoop](https://img.shields.io/badge/Hadoop-3.5.0-FFCC00?logo=apachehadoop&logoColor=black) ![Spark](https://img.shields.io/badge/Spark-4.3.0-E25A1C?logo=apachespark&logoColor=white) ![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white) ![Java](https://img.shields.io/badge/Java-17-ED8B00) ![Status](https://img.shields.io/badge/Status-In%20development-blue)

University project — DA381A Big Data Analytics.

## Overview

The project investigates indoor human walking movement using raw mmWave FMCW radar data. Hadoop HDFS provides storage, and Apache Spark with PySpark on YARN provides the processing environment. The analysis and visualization pipeline is under development.

## Environment

| Component | Version / configuration |
|---|---|
| Hadoop | 3.5.0 |
| Spark / PySpark | 4.3.0 |
| Java | OpenJDK 17 |
| Python | 3.12 |
| Deployment | Single-node pseudo-distributed; HDFS replication 1 |
| HDFS endpoint | `hdfs://127.0.0.1:9000` |

Each teammate runs a separate local cluster on native Linux or Windows with Ubuntu 24.04 via WSL 2.

## Repository structure

```text
config/hadoop/       Hadoop configuration files
config/spark/        Spark configuration files
scripts/             Setup and verification scripts
src/preprocessing/   Data preparation
src/analysis/        Radar data analysis
src/visualization/   Plots and results presentation
docs/                Setup and dataset manifest
```

Follow the [setup guide](docs/setup.md) to install the cluster or verify an existing lab with a small text sample.

## Dataset

The original data and generated outputs are kept outside Git. Record the source URL, original file manifest, download dates, sizes and checksums in [dataset notes](docs/dataset.md). Keep the original raw data and use a separate HDFS location for processed data.

## Local dashboards

- HDFS: http://localhost:9870
- YARN: http://localhost:8088

The dashboards are available when the respective Hadoop services are running.

## Reproducibility

The installers use the configuration in `config/` and verify the Apache release checksums. The [verification steps](docs/setup.md#verify-hdfs-mapreduce-and-spark) compare Hadoop and PySpark word counts on the same HDFS file.
