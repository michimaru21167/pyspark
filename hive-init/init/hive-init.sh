#!/bin/bash
set -euo pipefail

echo "[hive-init] starting..."

# -------------------------
# MySQL待機
# -------------------------
echo "[hive-init] waiting mysql..."
until mysql -hmysql -uhive -phive metastore -e 'SELECT 1' >/dev/null 2>&1; do
  sleep 2
done
echo "[hive-init] mysql ready"

# -------------------------
# HDFS待機（DataNode数で判定）
# -------------------------
echo "[hive-init] waiting HDFS datanodes..."

for i in $(seq 1 60); do
  COUNT=$(hdfs dfsadmin -report 2>/dev/null | grep "Live datanodes" | awk '{print $3}' | tr -d '():')
  echo "datanodes: $COUNT"

  if [ -n "$COUNT" ] && [ "$COUNT" -ge 3 ]; then
    break
  fi

  sleep 3
done

echo "[hive-init] waiting for HDFS safe mode off..."

until hdfs dfsadmin -safemode get | grep -q "OFF"; do
  echo "waiting safe mode..."
  sleep 5
done

echo "[hive-init] HDFS ready"

# -------------------------
# HDFS初期ディレクトリ作成
# -------------------------
echo "[hive-init] creating HDFS dirs..."

hdfs dfs -mkdir -p /tmp || true
hdfs dfs -mkdir -p /tmp/hive || true
hdfs dfs -mkdir -p /user/hive/warehouse || true

hdfs dfs -mkdir -p /spark-events || true

hdfs dfs -chmod -R 1777 /tmp || true
hdfs dfs -chmod -R 777 /user/hive || true

hdfs dfs -chmod 777 /spark-events || true

echo "[hive-init] HDFS init done"

# -------------------------
# Hive Metastore schema初期化
# -------------------------
echo "[hive-init] checking schema..."

if schematool -dbType mysql -info 2>/dev/null | grep -q "Hive"; then
  echo "[hive-init] schema already exists"
else
  echo "[hive-init] initializing schema..."
  schematool -dbType mysql -initSchema
fi

echo "[hive-init] DONE"
