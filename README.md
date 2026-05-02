## 全体方針（重要）

この環境はDocker Composeの profilesで3層構造になっています：
- 基盤（常時）
- 開発系（dev）
- バッチ・分析系（batch / bi / stream）

## 基本起動

HDFS + Hive + Sparkクラスタのコア全部

#### 基盤系（通常起動）
```
docker compose up -d
```
起動されるもの（profilesなし）
- mysql
- phpmyadmin
- namenode
- datanode1
- hive-init
- hive-metastore
- hive-server2
- spark-master
- spark-worker1
- zookeeper
- kafka
- redis

#### 基盤系（フル起動）
```
docker compose --profile full up -d
```
起動されるもの（profilesなし）
- mysql
- phpmyadmin
- namenode
- datanode1
- datanode2
- hive-init
- hive-metastore
- hive-server2
- spark-master
- spark-worker1
- spark-worker2
- zookeeper
- kafka
- redis

## 開発環境を含める（dev）
```
docker compose --profile dev up -d
```

#### 追加で起動：
- spark-client
- jupyter

#### 用途：
- PySpark手動実行
- ノートブック開発
- SQL検証

## バッチ実行環境（batch）
```
docker compose --profile batch up -d
```

#### 追加で起動：
- spark-submit-runner

#### 用途：
- spark-submit実行
- ETLバッチ

## BI系（Superset）
```
docker compose --profile bi up -d
```

#### 追加：
- superset

#### 用途：
- Hive / Spark SQL可視化

## ストリーミング系（stream）
```
docker compose --profile stream up -d
```

#### 追加：
- node-app

#### 用途：
- Kafka連携アプリ
- APIサーバ

## よく使う起動パターン
#### フル起動（全部）
```
docker compose --profile full --profile dev --profile batch --profile bi --profile stream up -d
```

#### 軽量開発（おすすめ）
```
docker compose up -d
docker compose --profile dev up -d
```

実務ではこれが一番多い

#### バッチのみ
```
docker compose --profile batch up spark-submit-runner
```

#### 停止
```
docker compose down
```
