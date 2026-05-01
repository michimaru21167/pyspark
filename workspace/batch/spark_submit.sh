#!/bin/bash
set -euo pipefail

echo "[spark-submit-runner] start"
date

# -------------------------
# CLI引数パース
# -------------------------
JOB=""
ENV="dev"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --job)
      JOB="$2"
      shift 2
      ;;
    --env)
      ENV="$2"
      shift 2
      ;;
    *)
      echo "[ERROR] Unknown option: $1"
      exit 1
      ;;
  esac
done

if [ -z "$JOB" ]; then
  echo "[ERROR] --job is required"
  exit 1
fi

APP="jobs.etl.${JOB}"

echo "[INFO] JOB: $JOB"
echo "[INFO] ENV: $ENV"
echo "[INFO] APP: $APP"
echo "[INFO] MASTER: ${SPARK_MASTER_URL}"
echo "[INFO] METASTORE: ${HIVE_METASTORE_URIS}"

# -------------------------
# ログ
# -------------------------
LOG_DIR=/workspace/logs
mkdir -p ${LOG_DIR}
LOG_FILE=${LOG_DIR}/${JOB}_$(date +%Y%m%d_%H%M%S).log

echo "[INFO] LOG: ${LOG_FILE}"

# -------------------------
# retry
# -------------------------
MAX_RETRIES=3
COUNT=0

until [ $COUNT -ge $MAX_RETRIES ]
do
  echo "[INFO] Attempt: $((COUNT+1))"

  spark-submit \
    --master ${SPARK_MASTER_URL} \
    --conf spark.hadoop.hive.metastore.uris=${HIVE_METASTORE_URIS} \
    /workspace/jobs/main.py \
    --job "${JOB}" \
    --env "${ENV}" \
    2>&1 | tee -a ${LOG_FILE}

  EXIT_CODE=${PIPESTATUS[0]}

  if [ $EXIT_CODE -eq 0 ]; then
    echo "[spark-submit-runner] success"
    date
    exit 0
  fi

  COUNT=$((COUNT+1))
  echo "[WARN] Failed (exit=${EXIT_CODE}), retry ${COUNT}/${MAX_RETRIES}"
  sleep 5
done

echo "[ERROR] All retries failed"
exit 1
