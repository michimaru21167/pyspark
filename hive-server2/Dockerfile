FROM eclipse-temurin:8-jdk

RUN apt-get update && apt-get install -y \
    tar \
    net-tools \
    netcat-openbsd

# =========================
# LANGUAGE
# =========================
ENV LANG=C.UTF-8
ENV LC_ALL=C.UTF-8
ENV JAVA_TOOL_OPTIONS="-Dfile.encoding=UTF-8"
ENV PYTHONIOENCODING=utf-8

# =========================
# Java
# =========================
ENV JAVA_HOME=/opt/java/openjdk
ENV PATH=$JAVA_HOME/bin:$PATH

# =========================
# Hive
# =========================
ENV HIVE_HOME=/opt/hive
ENV HIVE_CONF_DIR=/etc/hive/conf
ENV PATH=$PATH:$HIVE_HOME/bin

COPY hadoop/resources/apache-hive-2.3.9-bin.tar.gz /tmp/
RUN tar -xzf /tmp/apache-hive-2.3.9-bin.tar.gz -C /opt/ \
    && mv /opt/apache-hive-2.3.9-bin $HIVE_HOME

RUN mkdir -p $HIVE_CONF_DIR

# =========================
# Spark
# =========================
ENV SPARK_HOME=/opt/spark
ENV PATH=$SPARK_HOME/bin:$PATH
ENV SPARK_CLASSPATH=$SPARK_HOME/jars/*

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
ENV PATH=$PATH:$HADOOP_HOME/bin

COPY hadoop/resources/hadoop-2.7.7.tar.gz /tmp/
RUN tar -xzf /tmp/hadoop-2.7.7.tar.gz -C /opt/ \
 && mv /opt/hadoop-2.7.7 $HADOOP_HOME \
 && rm /tmp/hadoop-2.7.7.tar.gz

# =========================
# JDBC
# =========================
COPY hadoop/resources/mysql-connector-java-5.1.49.tar.gz /tmp/
RUN tar -xzf /tmp/mysql-connector-java-5.1.49.tar.gz -C /tmp/ \
 && find /tmp -name "*.jar" -exec cp {} $HIVE_HOME/lib/ \;

# =========================
# 安定化（重要）
# =========================
RUN mkdir -p $HIVE_HOME/logs \
 && mkdir -p /tmp/hive

WORKDIR $HIVE_HOME

EXPOSE 10000

CMD ["bash", "-c", "\
echo 'waiting metastore...'; \
until nc -z hive-metastore 9083; do sleep 2; done; \
echo 'waiting hdfs...'; \
until hdfs dfs -ls / >/dev/null 2>&1; do sleep 2; done; \
echo 'starting hiveserver2'; \
exec hiveserver2 --hiveconf hive.root.logger=INFO,console \
"]
