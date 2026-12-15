"""Count words in the Hadoop lab's existing HDFS sample using a YARN executor."""
import sys
from operator import add

from pyspark.sql import SparkSession


if __name__ == "__main__":
    spark = SparkSession.builder.appName("Radar HDFS sample word count").getOrCreate()
    try:
        sc = spark.sparkContext
        if sc.master != "yarn":
            raise RuntimeError(f"Expected YARN, got {sc.master}")
        source = sys.argv[1]
        if not source.startswith("hdfs://"):
            raise ValueError("Supply the HDFS URI of the lab sample")
        counts = dict(sc.textFile(source).flatMap(str.split)
                      .map(lambda word: (word, 1)).reduceByKey(add).collect())
        print(f"Spark {spark.version}, master={sc.master}, application={sc.applicationId}")
        print(f"Word counts: {sorted(counts.items())}")
        if counts != {"hadoop": 1, "radar": 2}:
            raise RuntimeError(f"Unexpected sample contents: {counts}")
    finally:
        spark.stop()
