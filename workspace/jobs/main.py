import sys
import importlib
import argparse
from pyspark.sql import SparkSession

sys.path.append("/workspace")

from jobs.job_registry import JOB_MAP

def create_spark():
    return (
        SparkSession.builder
        .appName("batch-job")
        .enableHiveSupport()
        .getOrCreate()
    )


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("--job", required=True)
    parser.add_argument("--env", default="dev")
    return parser.parse_args()


def main():
    args = parse_args()
    spark = create_spark()

    try:
        print(f"[INFO] job={args.job}, env={args.env}")

        # job取得
        if args.job not in JOB_MAP:
            raise ValueError(
                f"Unknown job: {args.job}. "
                f"Available jobs: {list(JOB_MAP.keys())}"
            )
        
        job_def = JOB_MAP[args.job]

        # enabledチェック
        if not job_def.get("enabled", True):
            raise ValueError(f"Job disabled: {args.job}")
        
        # module解決
        module_path = job_def["module"]
        module = importlib.import_module(module_path)

        # 実行
        module.run_job(spark, args.env)

    finally:
        spark.stop()


if __name__ == "__main__":
    main()
