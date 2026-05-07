# jobs/etl/unity_sample_job.py
import subprocess
import sys
from pyspark.sql import SparkSession

ENV_CONFIG = {
    "dev": {
        "sql":       "file:///workspace/sql/etl.sql",
        "struct":    "file:///workspace/schema/jinko_schema.json",
        "file":      "file:///workspace/data/jinko.csv",
        "tableName": "jinko",
        "sqlBinding": "GENGO=昭和",
    },
    "prod": {
        "sql":       "hdfs://namenode:8020/sql/jinko_etl.sql",
        "struct":    "hdfs://namenode:8020/schema/jinko.json",
        "file":      "hdfs://namenode:8020/data/jinko.csv",
        "tableName": "jinko",
        "sqlBinding": "GENGO=昭和",
    },
}

def run_job(spark: SparkSession, env: str):
    config = ENV_CONFIG.get(env)
    if config is None:
        raise ValueError(f"Unknown env: {env}")

    # ★ 先にSparkSessionを停止する
    spark.stop()

    # spark_etl_sample.py をサブプロセスとして呼び出す
    cmd = [
        sys.executable,
        "/workspace/scripts/spark_etl_sample.py",
        "--appName", "unity_etl",
        "--sql",       config["sql"],
        "--struct",    config["struct"],
        "--file",      config["file"],
        "--tableName", config["tableName"],
        "--sqlBinding", config["sqlBinding"],
    ]

    print(f"[INFO] cmd: {' '.join(cmd)}")

    result = subprocess.run(cmd, check=False)

    if result.returncode != 0:
        raise RuntimeError(
            f"spark_etl_sample.py failed with exit code {result.returncode}"
        )