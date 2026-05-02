from superset.app import create_app
from superset import db

app = create_app()

with app.app_context():
    from superset.models.core import Database

    URI = "hive://hive-server2:10000/default"

    existing = (
        db.session.query(Database)
        .filter_by(database_name="hive")
        .first()
    )

    if not existing:
        db_obj = Database(
            database_name="hive",
            sqlalchemy_uri=URI,
            expose_in_sqllab=True,
            allow_run_async=True,
        )
        db.session.add(db_obj)
        db.session.commit()
        print("Hive database created")
