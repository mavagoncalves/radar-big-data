SHELL := /bin/bash
.ONESHELL:
.PHONY: start-hadoop ready-hadoop verify-hadoop stop-hadoop

# Starts Hadoop
start-hadoop:
	bash scripts/run-hadoop.sh

# Checks Readiness
ready-hadoop:
	source ~/radar-spark/env.sh
	jps -l
	hdfs dfsadmin -report
	yarn node -list
	python3 -c 'import pyspark; print(pyspark.__version__)'

# Verify HDFS, MapReduce and Spark
verify-hadoop:
	bash scripts/verify-hadoop.sh
	read -r -p "HDFS sample URI: " $$sample
	spark-submit --master yarn --deploy-mode client scripts/verify-spark.py "$$sample"

# Stops Cluster
stop-hadoop:
	source ~/radar-hadoop/env.sh
	yarn --daemon stop nodemanager
	yarn --daemon stop resourcemanager
	hdfs --daemon stop secondarynamenode
	hdfs --daemon stop datanode
	hdfs --daemon stop namenode