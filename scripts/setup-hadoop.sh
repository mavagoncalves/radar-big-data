#!/usr/bin/env bash
# Run as the project user on Linux or WSL, after installing OpenJDK 17.
set -euo pipefail
umask 077
version=3.5.0
base="$HOME/radar-hadoop"
[[ $(id -u) != 0 ]] || { echo "Run as a regular Linux user."; exit 1; }
repo=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
source "$repo/config/hadoop/env.sh"
"$JAVA_HOME/bin/javac" -version 2>&1 | grep -Eq '^javac 17([.]|$)' || {
  echo "Select a Java 17 JDK with JAVA_HOME." >&2
  exit 1
}
# mkdir without -p reserves a new installation and protects existing storage.
mkdir "$base"
cd "$base"
archive="hadoop-$version.tar.gz"
release="https://downloads.apache.org/hadoop/common/hadoop-$version"
for file in "$archive.sha512" "$archive"; do
  curl -fL --retry 3 -o "$file" "$release/$file" ||
    curl -fL --retry 3 -o "$file" "https://archive.apache.org/dist/hadoop/common/hadoop-$version/$file"
done
digest=$(grep -Eo '[[:xdigit:]]{128}' "$archive.sha512")
printf '%s  %s\n' "$digest" "$archive" | sha512sum -c -
tar -xzf "$archive"
cp "$repo/config/hadoop/env.sh" "$base/env.sh"
cp -r "$HADOOP_HOME/etc/hadoop" "$HADOOP_CONF_DIR"
cp "$repo"/config/hadoop/{core,hdfs,mapred,yarn}-site.xml "$repo/config/hadoop/hadoop-env.sh" "$HADOOP_CONF_DIR/"
mkdir logs run namenode datanode checkpoint tmp
# Initialize only a fresh directory owned by this setup.
if [[ $(hdfs getconf -confKey dfs.namenode.name.dir) != "file://$base/namenode" ]]; then
  echo "The configured NameNode path differs from the new lab directory." >&2
  exit 1
fi
hdfs namenode -format -nonInteractive
