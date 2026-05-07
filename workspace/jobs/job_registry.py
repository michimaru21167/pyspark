# /workspace/jobs/job_registry.py

JOB_MAP = {
    "example_job": {
        "module": "jobs.etl.example_job",
        "description": "テスト用ETL",
        "owner": "Michimaru",
        "enabled": True
    },
    "unity_sample_job": {
        "module": "jobs.etl.unity_sample_job",
        "description": "Udemyサンプル用ETL",
        "owner": "Michimaru",
        "enabled": True
    },
    "unity_enshu_job": {
        "module": "jobs.etl.unity_enshu_job",
        "description": "Udemy演習用ETL",
        "owner": "Michimaru",
        "enabled": True
    }
}
