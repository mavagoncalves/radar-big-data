# Setup and verification

Run one local cluster per machine. The scripts use Bash, a regular Linux account and its Linux home directory. The original Ubuntu 24.04 WSL 2 lab passed HDFS readback, MapReduce and PySpark word counts on 3 December 2026. Native Linux uses the same scripts. The instructions below target x86-64 Ubuntu 24.04.

## Choose a terminal

**Native Linux** — open a terminal. On other distributions, install the equivalent tools for your package manager, including OpenJDK 17, Python 3.11 or newer, GNU core utilities, procps, curl, tar and gzip.

**Windows 11** — in PowerShell, run `wsl --list --verbose`. If Ubuntu is missing, run `wsl --install -d Ubuntu-24.04` with administrator approval, restart if prompted and create a regular Ubuntu account. Open Ubuntu with `wsl -d Ubuntu-24.04`. For the existing lab use `wsl -d Ubuntu-24.04 -u radar`. Keep the launcher terminal open while using the cluster.

Run all remaining commands in Linux. Start in the repository root in each terminal. An existing installation can go directly to [Start the cluster](#start-the-cluster), or to verification if already running.

## Fresh installation

Install any missing prerequisites on Ubuntu. The package commands require administrator privileges.

```bash
sudo apt-get update
sudo apt-get install openjdk-17-jdk-headless python3 curl ca-certificates tar gzip procps diffutils
javac -version
python3 --version
bash scripts/setup-hadoop.sh
bash scripts/setup-spark.sh
```

If several JDKs are installed, export JAVA_HOME pointing to JDK 17 before setup and in each new shell. Otherwise the environment resolves the active javac executable. Each installer downloads its pinned archive, checks SHA-512 and requires a new directory. Hadoop initializes the new NameNode once. Never rerun installation to restart services or reformat existing storage.

Hadoop copies the distribution defaults into `~/radar-hadoop/conf` and overlays the four site XML files and hadoop-env.sh from config/hadoop. The XML uses Java's `${user.home}` for local storage. HDFS uses replication one and listens at `hdfs://127.0.0.1:9000`. The daemons start individually without SSH.

Spark reads the Hadoop XML through HADOOP_CONF_DIR and YARN_CONF_DIR. The Spark installer copies config/spark/spark-defaults.conf into the release's conf directory. It selects YARN client mode with one executor, one core and 1 GiB of executor heap. Loopback addresses assume a single machine. The Spark environment loads the Hadoop environment and exposes the bundled PySpark and Py4J libraries to /usr/bin/python3. Source it in each working shell.

## Start the cluster

In the first terminal run the launcher once. It stays in the foreground while the NameNode is running.

```bash
bash scripts/run-hadoop.sh
```

In a second terminal open the repository root and check readiness.

```bash
source ~/radar-spark/env.sh
jps -l
hdfs dfsadmin -report
yarn node -list
python3 -c 'import pyspark; print(pyspark.__version__)'
```

Look for NameNode, DataNode, SecondaryNameNode, ResourceManager and NodeManager, one live DataNode, one running YARN node and PySpark 4.3.0. For startup errors inspect `~/radar-hadoop/logs`. The [HDFS](http://localhost:9870) and [YARN](http://localhost:8088) dashboards are local to the host.

## Verify HDFS, MapReduce and Spark

Run the following in the second terminal. Paste the URI printed after **Spark input** at the prompt.

```bash
bash scripts/verify-hadoop.sh
read -r -p "HDFS sample URI: " sample
spark-submit --master yarn --deploy-mode client scripts/verify-spark.py "$sample"
```

Each Hadoop check creates a unique sample under your HDFS user directory, compares its bytes after upload and runs MapReduce. Spark reads the same sample and verifies the counts independently. Both jobs should count **hadoop** once and **radar** twice. Use `yarn application -status APPLICATION_ID` with the printed Spark ID to confirm SUCCEEDED. The checks use synthetic text only.

## Stop the cluster

After jobs finish, run these commands from the second terminal. The launcher exits within about 30 seconds.

```bash
source ~/radar-hadoop/env.sh
yarn --daemon stop nodemanager
yarn --daemon stop resourcemanager
hdfs --daemon stop secondarynamenode
hdfs --daemon stop datanode
hdfs --daemon stop namenode
```
