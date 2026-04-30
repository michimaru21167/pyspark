FROM python:3.9.18-slim as python
FROM eclipse-temurin:8-jdk

COPY --from=python /usr/local /usr/local
ENV PATH=/usr/local/bin:$PATH

RUN apt-get update && apt-get install -y \
    gcc g++ build-essential libffi-dev libssl-dev \
    && rm -rf /var/lib/apt/lists/*

COPY spark/resources/spark-3.2.4-bin-hadoop2.7.tgz /tmp/spark.tgz

RUN mkdir -p /opt && \
    tar -xvzf /tmp/spark.tgz -C /opt && \
    mv /opt/spark-3.2.4-bin-hadoop2.7 /opt/spark

ENV SPARK_HOME=/opt/spark
ENV PATH=/opt/spark/bin:$PATH

WORKDIR /workspace
