#!/usr/bin/env bash
set -euo pipefail
source "$HOME/radar-hadoop/env.sh"
hdfs dfsadmin -safemode wait
hdfs dfsadmin -report
yarn node -list
sample=$(mktemp -d)
dest="/user/$(id -un)/checks/$(basename "$sample")"
printf 'radar radar hadoop\n' > "$sample/input.txt"
hdfs dfs -mkdir -p "$dest"
hdfs dfs -put "$sample/input.txt" "$dest/input.txt"
hdfs dfs -cat "$dest/input.txt" | tee "$sample/readback.txt"
cmp "$sample/input.txt" "$sample/readback.txt"
echo "HDFS byte-for-byte readback passed at $dest/input.txt"
hadoop jar "$HADOOP_HOME/share/hadoop/mapreduce/hadoop-mapreduce-examples-3.5.0.jar" wordcount "$dest/input.txt" "$dest/counts"
hdfs dfs -cat "$dest/counts/part-r-*" | tee "$sample/counts.txt"
printf 'hadoop\t1\nradar\t2\n' | cmp - "$sample/counts.txt"
echo "YARN word count passed."
echo "Spark input: hdfs://$dest/input.txt"
