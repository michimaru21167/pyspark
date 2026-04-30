# 📊 PySpark Data Platform（Docker Compose構成）

本プロジェクトは、**古いHadoop / Spark /
Hiveスタックをベースにしたローカルデータ基盤環境**です。\
データエンジニアリング学習・検証用途として、以下のコンポーネントを統合しています。

------------------------------------------------------------------------

# 🧱 システム構成概要

## ✔ 利用技術スタック

-   Hadoop HDFS（2.7系ベース）
-   Hive（Metastore + HiveServer2）
-   MySQL（Hive Metastore / Superset DB）
-   Apache Spark Standalone（3.2系想定）
-   Kafka + Zookeeper
-   JupyterLab（PySpark開発）
-   Superset（BIツール）
-   Node.js（Kafka Producer / API）
-   PySpark Client

------------------------------------------------------------------------

# 🧩 システム構成図

                            ┌──────────────────────┐
                            │      Jupyter         │
                            └─────────┬────────────┘
                                      │ Spark Submit
                                      ▼
                            ┌──────────────────────┐
                            │    Spark Master      │
                            └──────┬───────┬───────┘
                                   │       │
                   ┌───────────────┘       └───────────────┐
                   ▼                                       ▼
         ┌──────────────────┐                 ┌──────────────────┐
         │ Spark Worker 1   │                 │ Spark Worker 2   │
         └──────────────────┘                 └──────────────────┘

                                      │
                                      ▼
                         ┌────────────────────────┐
                         │   Hive Metastore       │
                         └──────────┬─────────────┘
                                    │
                                    ▼
                         ┌────────────────────────┐
                         │        MySQL           │
                         └────────────────────────┘

                                      │
                                      ▼
                    ┌──────────────────────────────┐
                    │          HDFS                │
                    │ NameNode + DataNode 1/2     │
                    └──────────────────────────────┘

    Kafka:
    Node.js → Kafka → Spark Streaming / Consumer

    BI:
    Superset → MySQL / Hive / Spark SQL

------------------------------------------------------------------------

# 🐳 Docker Compose 構成概要

  カテゴリ         コンポーネント
  ---------------- ----------------
  ストレージ       HDFS
  メタストア       Hive + MySQL
  処理基盤         Spark
  ストリーミング   Kafka
  BI               Superset
  開発             Jupyter
  API              Node.js

------------------------------------------------------------------------

# 🧩 各コンポーネント

## Hadoop

-   NameNode: http://localhost:19870
-   HDFS: hdfs://namenode:8020

## Hive

-   Metastore: 19083
-   HiveServer2: 10000

## MySQL

-   Port: 13306

## Spark

-   UI: http://localhost:18080
-   Master: spark://spark-master:7077

## Kafka

-   9092

## Jupyter

-   http://localhost:28888

## Superset

-   http://localhost:18088

## Node.js

-   http://localhost:13000

------------------------------------------------------------------------

# 🚀 起動

``` bash
docker compose build
docker compose up -d
```

------------------------------------------------------------------------

# 🧪 動作確認

## Spark

``` bash
docker exec -it pyspark-client pyspark --master spark://spark-master:7077
```

## HDFS

``` bash
docker exec -it namenode hdfs dfs -ls /
```

## Hive

``` bash
docker exec -it hive-server2 beeline -u jdbc:hive2://localhost:10000
```

------------------------------------------------------------------------

# ⚠️ 注意

-   Hadoop 2.7系（古い）
-   Spark 3.2系
-   開発用途のみ
