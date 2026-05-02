#!/bin/bash
set -e

echo "[superset] waiting mysql..."
until (echo > /dev/tcp/mysql/3306) >/dev/null 2>&1; do
  sleep 2
done

echo "[superset] waiting hive..."
until (echo > /dev/tcp/hive-server2/10000) >/dev/null 2>&1; do
  sleep 2
done

echo "[superset] db upgrade"
superset db upgrade

echo "[superset] create admin"
superset fab create-admin \
  --username admin \
  --firstname admin \
  --lastname admin \
  --email admin@example.com \
  --password admin || true

echo "[superset] init"
superset init

echo "[superset] create hive connection (python way)"
python /app/init_superset.py

# echo "[superset] create hive connection"
# superset databases create \
#   --database-name hive \
#   --sqlalchemy-uri hive://hive-server2:10000/default || true

echo "[superset] start"
exec gunicorn \
  -w 2 \
  -k gevent \
  --timeout 300 \
  -b 0.0.0.0:8088 \
  "superset.app:create_app()"
