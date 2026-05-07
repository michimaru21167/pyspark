# 🔥 PySpark Data Platform

ローカル開発向けの **Apache Spark + Hadoop + Hive** フルスタックデータ基盤です。  
Kafka によるストリーム処理、Jupyter による対話分析の一式を Docker Compose で構築しております。

---

## 📐 アーキテクチャ

```
┌─────────────────────────────────────────────────────────────────┐
│                        pyspark_net                              │
│                                                                 │
│  ┌──────────────┐    ┌──────────────┐    ┌──────────────────┐  │
│  │  spark-master│◄───│spark-worker1 │    │   spark-worker2  │  │
│  │  :8080       │    │  1G / 1core  │    │   1G / 1core     │  │
│  └──────┬───────┘    └──────────────┘    └──────────────────┘  │
│         │                                                       │
│  ┌──────▼───────┐    ┌──────────────┐    ┌──────────────────┐  │
│  │hive-metastore│    │  namenode    │    │  datanode1/2     │  │
│  │  thrift:9083 │    │  HDFS:8020   │    │                  │  │
│  └──────┬───────┘    └──────────────┘    └──────────────────┘  │
│         │                                                       │
│  ┌──────▼───────┐    ┌──────────────┐    ┌──────────────────┐  │
│  │    mysql     │    │  hive-server2│    │   phpmyadmin     │  │
│  │  metastore   │    │  HiveQL:10000│    │   :8080          │  │
│  └──────────────┘    └──────────────┘    └──────────────────┘  │
└─────────────────────────────────────────────────────────────────┘
```

---

## 🛠️ サービス一覧

### コアサービス（常時起動）

| サービス | コンテナ名 | ポート (ホスト) | 概要 |
|---|---|---|---|
| MySQL | `mysql` | `13306` | Hive メタストア用 DB |
| phpMyAdmin | `phpmyadmin` | `18080` | MySQL 管理 UI |
| HDFS NameNode | `namenode` | `15070` | HDFS Web UI (50070) |
| HDFS DataNode 1/2 | `datanode1/2` | — | データノード ×2 |
| Hive Metastore | `hive-metastore` | — | Thrift 9083 |
| Hive Server2 | `hive-server2` | `10000` | HiveQL エンドポイント |
| Spark Master | `spark-master` | `18081` | Spark Web UI |
| Spark Worker 1 | `spark-worker1` | `18082` | 1G RAM / 1 core |
| Spark Worker 2 | `spark-worker2` | `18083` | 1G RAM / 1 core |

### オプションサービス（profile 指定で起動）

| サービス | Profile | ポート (ホスト) | 概要 |
|---|---|---|---|
| Jupyter Lab | `analysis` | `18888`, `14040` | ノートブック + Spark UI |
| Kafka | `stream` | — | メッセージブローカー |
| Zookeeper | `stream` | — | Kafka 調整サービス |
| Node.js App | `stream` | `13000` | ストリーム処理アプリ |
| Spark History Server | `monitoring` | `18084` | ジョブ履歴 UI |
| Spark Submit Runner | `batch` | — | バッチジョブ実行 |
| Spark Client | `tools` | — | PySpark インタラクティブ |

---

## 🚀 クイックスタート

### 前提条件

- Docker Engine 24+
- Docker Compose v2.20+
- メモリ: 16GB 以上推奨

### 1. コアスタックを起動

```bash
docker compose up -d
```

起動順序は自動制御されます（NameNode → DataNode → Hive Init → Hive Metastore → Spark）。

### 2. 動作確認

```bash
# 全コンテナのステータス確認
docker compose ps

# Spark Master UI
open http://localhost:18081

# HDFS NameNode UI
open http://localhost:15070

# phpMyAdmin
open http://localhost:18080
```

---

## 🧩 プロファイル別の起動

特定の用途に合わせてオプションサービスを追加起動できます。

```bash
# Jupyter Lab で分析する場合
docker compose --profile analysis up -d

# Kafka ストリーム処理を使う場合
docker compose --profile stream up -d

# 複数プロファイルの組み合わせ
docker compose --profile analysis --profile bi up -d

# すべてのサービスを起動
docker compose --profile analysis --profile bi --profile stream --profile monitoring up -d
```

---

## 💡 使い方

### PySpark ジョブを実行する

```bash
# spark-client コンテナで PySpark シェル起動
docker compose --profile tools run --rm spark-client pyspark

# スクリプトを spark-submit で実行
docker compose --profile tools run --rm spark-client \
  spark-submit /workspace/your_script.py
```

### バッチジョブを実行する

```bash
# workspace/batch/spark_submit.sh を起動スクリプトとして実行
docker compose --profile batch run --rm spark-submit-runner
```

### Jupyter Lab を開く

```bash
docker compose --profile analysis up -d jupyter
open http://localhost:18888
```

> トークン・パスワードなしでアクセスできます（ローカル開発用設定）。

### Hive に接続する（beeline）

```bash
docker exec -it hive-server2 beeline -u jdbc:hive2://localhost:10000
```

---

## 📁 ディレクトリ構成

```
.
├── docker-compose.yaml
├── workspace/              # 作業ディレクトリ（全コンテナ共有）
│   └── batch/
│       └── spark_submit.sh
├── hadoop/
│   ├── conf/               # Hadoop 設定ファイル
│   └── share/              # Hadoop ライブラリ
├── hive-common/conf/       # Hive 設定ファイル
├── hive-init/              # スキーマ初期化用 Dockerfile
├── hive-metastore/         # Hive Metastore Dockerfile
├── hive-server2/           # Hive Server2 Dockerfile
├── spark/
│   ├── Dockerfile
│   └── conf/
│       └── spark-defaults.conf
├── mysql/
│   ├── Dockerfile
│   ├── data/               # MySQL データ永続化
│   └── init/init.sql
├── jupyter/Dockerfile
├── superset/
│   ├── Dockerfile
│   ├── conf/
│   └── init/
├── kafka/Dockerfile
├── zookeeper/Dockerfile
└── node-app/
    ├── Dockerfile
    └── ...
```

---

## 🔧 設定

### 環境変数（主要なもの）

| 変数 | デフォルト値 | 説明 |
|---|---|---|
| `MYSQL_ROOT_PASSWORD` | `p@ssw0rd` | MySQL root パスワード |
| `MYSQL_USER` / `MYSQL_PASSWORD` | `hive` / `hive` | Hive 用 DB ユーザー |
| `SPARK_WORKER_MEMORY` | `1G` | ワーカーあたりのメモリ |
| `SPARK_WORKER_CORES` | `1` | ワーカーあたりの CPU コア数 |
| `TZ` | `Asia/Tokyo` | タイムゾーン |

### Spark ワーカーのリソースを変更する

`docker-compose.yaml` の `spark-worker1` / `spark-worker2` セクションを編集します。

```yaml
environment:
  SPARK_WORKER_MEMORY: 4G   # メモリを増やす
  SPARK_WORKER_CORES: 2     # コア数を増やす
```

---

## 🌐 ポート一覧（ホストからアクセス）

| URL | サービス |
|---|---|
| http://localhost:18081 | Spark Master Web UI |
| http://localhost:18082 | Spark Worker 1 Web UI |
| http://localhost:18083 | Spark Worker 2 Web UI |
| http://localhost:18084 | Spark History Server |
| http://localhost:15070 | HDFS NameNode Web UI |
| http://localhost:18080 | phpMyAdmin |
| http://localhost:18888 | Jupyter Lab |
| http://localhost:18088 | Apache Superset |
| http://localhost:13000 | Node.js App |
| localhost:10000 | Hive Server2 (JDBC) |
| localhost:13306 | MySQL |

---

## 🗑️ クリーンアップ

```bash
# コンテナを停止・削除
docker compose down

# ボリューム（データ）も含めて完全削除
docker compose down -v
```

---

## 📝 ライセンス

MIT License
