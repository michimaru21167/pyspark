FROM eclipse-temurin:8-jdk

RUN apt-get update && apt-get install -y \
    netcat-openbsd \
    mysql-client

# =========================
# Java
# =========================
ENV JAVA_HOME=/opt/java/openjdk
ENV PATH=$JAVA_HOME/bin:$PATH

# =========================
# Hive
# =========================
ENV HIVE_HOME=/opt/hive
ENV HIVE_CONF_DIR=$HIVE_HOME/conf
ENV PATH=$PATH:$HIVE_HOME/bin

# https://archive.apache.org/dist/hive/stable-2/apache-hive-2.3.9-bin.tar.gz
COPY hadoop/resources/apache-hive-2.3.9-bin.tar.gz /tmp/
RUN tar -xzf /tmp/apache-hive-2.3.9-bin.tar.gz -C /opt/ \
    && mv /opt/apache-hive-2.3.9-bin $HIVE_HOME

# =========================
# Hadoop
# =========================
ENV HADOOP_HOME=/opt/hadoop
ENV HADOOP_CONF_DIR=/etc/hadoop/conf
ENV PATH=$PATH:$HADOOP_HOME/bin

# https://archive.apache.org/dist/hadoop/common/hadoop-2.7.7/hadoop-2.7.7.tar.gz
COPY hadoop/resources/hadoop-2.7.7.tar.gz /tmp/
RUN tar -xzf /tmp/hadoop-2.7.7.tar.gz -C /opt/ \
 && mv /opt/hadoop-2.7.7 $HADOOP_HOME \
 && rm /tmp/hadoop-2.7.7.tar.gz

# =========================
# JDBC
# =========================
# https://downloads.mysql.com/archives/get/p/3/file/mysql-connector-java-5.1.49.tar.gz
COPY hadoop/resources/mysql-connector-java-5.1.49.tar.gz /tmp/
RUN tar -xzf /tmp/mysql-connector-java-5.1.49.tar.gz -C /tmp/ \
 && find /tmp -name "*.jar" -exec cp {} $HIVE_HOME/lib/ \;

# =========================
# config
# =========================
COPY hive-common/conf/hive-site.xml $HIVE_CONF_DIR/hive-site.xml

# =========================
# init script
# =========================
COPY hive-init/init/hive-init.sh /opt/hive-init.sh
RUN chmod +x /opt/hive-init.sh

# =========================
# 安定化（重要）
# =========================
RUN mkdir -p $HIVE_HOME/logs \
 && mkdir -p /tmp/hive

# =========================
# 実行
# =========================
CMD ["/opt/hive-init.sh"]