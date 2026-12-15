#!/usr/bin/env bash
set -euo pipefail
umask 077
repo=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
source "$HOME/radar-hadoop/env.sh"
base="$HOME/radar-spark"
release=spark-4.3.0-bin-hadoop3
url=https://downloads.apache.org/spark/spark-4.3.0
mkdir "$base"
cd "$base"
for file in "$release.tgz.sha512" "$release.tgz"; do
  curl -fsSL --retry 3 "$url/$file" -o "$file" ||
    curl -fsSL --retry 3 "https://archive.apache.org/dist/spark/spark-4.3.0/$file" -o "$file"
done
sha512sum --check "$release.tgz.sha512"
tar -xzf "$release.tgz"
cp "$repo/config/spark/env.sh" "$base/env.sh"
cp "$repo/config/spark/spark-defaults.conf" "$release/conf/"
source "$base/env.sh"
python3 -c 'import pyspark; print("PySpark", pyspark.__version__)'
