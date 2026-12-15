#!/usr/bin/env bash
# Keep the WSL login session alive while the local cluster is running.
set -euo pipefail
source "$HOME/radar-hadoop/env.sh"
cd "$HOME"
is_running() {
  local pid
  read -r pid 2>/dev/null < "$HADOOP_PID_DIR/hadoop-$USER-$1.pid" || return 1
  [[ $pid =~ ^[0-9]+$ && -r /proc/$pid/cmdline ]] &&
    grep -Fq "proc_$1" "/proc/$pid/cmdline"
}
start_service() {
  if ! is_running "$2"; then
    "$1" --daemon start "$2"
  fi
}
start_service hdfs namenode
start_service hdfs datanode
start_service hdfs secondarynamenode
start_service yarn resourcemanager
start_service yarn nodemanager
while is_running namenode; do
  sleep 30
done
