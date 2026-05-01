FROM jupyter/base-notebook:python-3.9

USER root

# =========================
# OS依存
# =========================
RUN apt-get update && apt-get install -y \
    git \
    openjdk-8-jdk \
    gcc \
    g++ \
    build-essential \
    libffi-dev \
    libssl-dev \
    libsasl2-dev \
    && rm -rf /var/lib/apt/lists/*

# =========================
# LANGUAGE
# =========================
ENV LANG=C.UTF-8
ENV LC_ALL=C.UTF-8
ENV JAVA_TOOL_OPTIONS="-Dfile.encoding=UTF-8"
ENV PYTHONIOENCODING=utf-8

ENV JAVA_HOME=/usr/lib/jvm/java-8-openjdk-amd64
ENV PATH=$JAVA_HOME/bin:$PATH

RUN pip install --upgrade pip setuptools wheel

# =========================
# Hadoop設定
# =========================
RUN mkdir -p /etc/hadoop/conf

# =========================
# Spark設定
# =========================
ENV PYSPARK_PYTHON=python3
ENV PYSPARK_DRIVER_PYTHON=jupyter
ENV SPARK_CONF_DIR=/etc/spark/conf

# =========================
# Hive
# =========================
ENV HIVE_METASTORE_URIS=thrift://hive-metastore:9083

# =========================
# Python依存（ここが重要）
# =========================
COPY requirements/ /tmp/requirements/
RUN pip install --no-cache-dir -r /tmp/requirements/jupyter.txt \
 && jupyter server extension enable --py jupyterlab_git

# =========================
# Jupyter設定
# =========================
RUN mkdir -p /home/jovyan/.jupyter

RUN echo "c.NotebookApp.token = ''" >> /home/jovyan/.jupyter/jupyter_notebook_config.py && \
    echo "c.NotebookApp.password = ''" >> /home/jovyan/.jupyter/jupyter_notebook_config.py

# =========================
# Kafka connector
# =========================
RUN mkdir -p /opt/spark/jars

COPY spark/resources/spark-sql-kafka-0-10_2.12-3.2.4.jar /opt/spark/jars/
COPY spark/resources/spark-token-provider-kafka-0-10_2.12-3.2.4.jar /opt/spark/jars/
COPY spark/resources/kafka-clients-2.8.1.jar /opt/spark/jars/
COPY spark/resources/commons-pool2-2.6.2.jar /opt/spark/jars/
COPY spark/resources/lz4-java-1.7.1.jar /opt/spark/jars/
COPY spark/resources/snappy-java-1.1.8.4.jar /opt/spark/jars/
USER jovyan

WORKDIR /workspace
