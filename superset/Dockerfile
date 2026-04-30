FROM apache/superset:2.0.1

USER root

RUN apt-get update && apt-get install -y \
    netcat \
    netcat-openbsd \
    locales \
 && locale-gen ja_JP.UTF-8 \
 && rm -rf /var/lib/apt/lists/*

ENV LANG=ja_JP.UTF-8
ENV LC_ALL=ja_JP.UTF-8

RUN pip install --upgrade pip

RUN pip install --no-cache-dir \
    pymysql \
    redis \
    gevent \
    pyhive \
    thrift==0.16.0 \
    thrift-sasl \
    sasl \
    pure-sasl \
    SQLAlchemy==1.3.24 \
    sqlalchemy-utils

RUN mkdir -p /app/pythonpath

USER superset
