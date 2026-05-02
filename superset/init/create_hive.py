from superset import db
from superset.models.core import Database
from sqlalchemy import create_engine

URI = "hive://hive-server2:10000/default"

# 1. Superset側チェック
existing = db.session.query(Database).filter_by(database_name="Hive").first()

if not existing:
    # 2. Hive接続テスト
    engine = create_engine(URI)
    engine.connect()

    # 3. 登録
    db_obj = Database(
        database_name="Hive",
        sqlalchemy_uri=URI,
        expose_in_sqllab=True,
        allow_run_async=True,
    )
    db.session.add(db_obj)
    db.session.commit()
    print("Hive database created")
else:
    print("Hive database already exists")
