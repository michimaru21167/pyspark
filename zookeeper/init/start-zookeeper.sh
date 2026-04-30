#!/bin/bash
set -e

echo "Starting Zookeeper..."

ZOO_CFG=/opt/zookeeper/conf/zoo.cfg

# データディレクトリ設定
sed -i 's|^dataDir=.*|dataDir=/opt/zookeeper/data|' $ZOO_CFG

exec /opt/zookeeper/bin/zkServer.sh start-foreground
