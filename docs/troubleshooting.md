docker logs --tail 200 hive-server2

docker exec -it hive-server2 bash

docker logs -f hive-metastore

docker exec -it namenode hdfs dfs -ls /

### ポート疎通テスト
``` bash
$ docker exec -it superset bash
$ nc -zv hive-server2 10000
```

### JDBC接続テスト
``` bash
$ beeline -u jdbc:hive2://hive-server2:10000/default
```

netstat -tlnp | grep 10000

docker ps -a | findstr hive-metastore


docker compose down
docker compose up -d

docker compose restart hive-metastore
docker compose restart hive-server2

### HS2ログ
docker logs hive-server2 --tail 200

### Metastoreログ
docker logs hive-metastore --tail 200

### メモリ使用状況
docker stats

### 
docker logs hive-metastore --tail 300
