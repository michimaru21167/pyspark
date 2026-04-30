from superset import db
from superset.models.core import Database

# 既に存在するかチェック
existing = db.session.query(Database).filter_by(database_name="Hive").first()

if not existing:
    db_obj = Database(
        database_name="Hive",
        sqlalchemy_uri="hive://hive-server2:10000/default",
        expose_in_sqllab=True,
        allow_run_async=True,
    )
    db.session.add(db_obj)
    db.session.commit()
    print("Hive database created")
else:
    print("Hive database already exists")
