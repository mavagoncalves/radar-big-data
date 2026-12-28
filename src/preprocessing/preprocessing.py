from pathlib import Path

from pyspark.sql import SparkSession

from util.io_operations import raw_speed_dir, Speed, raw_dataset_directory


def preprocessing():
    spark = SparkSession.builder.appName("preprocessing").getOrCreate()
    HDFS_URI = "hdfs://127.0.0.1:9000"
    fast_uri = Path(HDFS_URI) / raw_speed_dir(Speed.FAST)
    slow_uri = Path(HDFS_URI) / raw_speed_dir(Speed.SLOW)
    pocket_uri = Path(HDFS_URI) / raw_speed_dir(Speed.SLOWPOCKET)
    background_file = Path(HDFS_URI) / raw_dataset_directory() / "Background" / "adc_Data.parquet"
    """
    - speed dir
    """
    try:
        sc = spark.sparkContext
        if sc.master != "yarn":
            raise RuntimeError(f"Expected YARN, got {sc.master}")


    finally:
        spark.stop()