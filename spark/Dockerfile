FROM python:3.9.18-slim as python
FROM eclipse-temurin:8-jdk

# =========================
# Pythonコピー
# =========================
COPY --from=python /usr/local /usr/local
ENV PATH=/usr/local/bin:$PATH

# =========================
# OSパッケージ
# =========================
RUN apt-get update && apt-get install -y \
    curl procps netcat-openbsd tar bash \
    gcc g++ libsasl2-dev python3-dev \
    && rm -rf /var/lib/apt/lists/*

# =========================
# LANGUAGE
# =========================
ENV LANG=C.UTF-8
ENV LC_ALL=C.UTF-8
ENV JAVA_TOOL_OPTIONS="-Dfile.encoding=UTF-8"
ENV PYTHONIOENCODING=utf-8

# =========================
# Spark
# =========================
ENV SPARK_HOME=/opt/spark
ENV PATH=$SPARK_HOME/bin:$PATH

COPY spark/resources/spark-3.2.4-bin-hadoop2.7.tgz /tmp/spark.tgz

RUN mkdir -p /opt && \
    tar -xvzf /tmp/spark.tgz -C /opt && \
    mv /opt/spark-3.2.4-bin-hadoop2.7 /opt/spark && \
    rm /tmp/spark.tgz

# =========================
# Hadoop
# =========================
ENV HADOOP_HOME=/opt/hadoop
ENV HADOOP_CONF_DIR=/etc/hadoop/conf

COPY hadoop/resources/hadoop-2.7.7.tar.gz /tmp/

RUN tar -xzf /tmp/hadoop-2.7.7.tar.gz -C /opt/ && \
    mv /opt/hadoop-2.7.7 $HADOOP_HOME && \
    rm /tmp/hadoop-2.7.7.tar.gz

# =========================
# Kafka / Hive JAR（重要）
# =========================
COPY spark/resources/spark-sql-kafka-0-10_2.12-3.2.4.jar $SPARK_HOME/jars/
COPY spark/resources/kafka-clients-2.8.1.jar $SPARK_HOME/jars/
COPY spark/resources/commons-pool2-2.6.2.jar $SPARK_HOME/jars/
COPY spark/resources/lz4-java-1.7.1.jar $SPARK_HOME/jars/
COPY spark/resources/snappy-java-1.1.8.4.jar $SPARK_HOME/jars/
COPY spark/resources/spark-token-provider-kafka-0-10_2.12-3.2.4.jar $SPARK_HOME/jars/

ENV SPARK_DIST_CLASSPATH=/opt/hadoop/share/hadoop/common/*:/opt/hadoop/share/hadoop/hdfs/*

# =========================
# Python requirements
# =========================
RUN pip install --upgrade pip

ARG REQUIREMENTS=none

COPY requirements/ /requirements/

RUN if [ "$REQUIREMENTS" != "none" ]; then \
      pip install --no-cache-dir -r /requirements/${REQUIREMENTS}; \
    fi

WORKDIR /opt/jobs
