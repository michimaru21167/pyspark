def run_job(spark, env: str):
    df = spark.sql("select 1")
    df.show()
