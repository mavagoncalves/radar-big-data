source "$HOME/radar-hadoop/env.sh"
export SPARK_HOME="$HOME/radar-spark/spark-4.3.0-bin-hadoop3"
export SPARK_CONF_DIR="$SPARK_HOME/conf"
export PYSPARK_PYTHON=/usr/bin/python3
export PATH="$SPARK_HOME/bin:$PATH"
for spark_zip in "$SPARK_HOME"/python/lib/{pyspark,py4j-*}.zip; do
  export PYTHONPATH="$spark_zip${PYTHONPATH:+:$PYTHONPATH}"
done
unset spark_zip
