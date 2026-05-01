FROM eclipse-temurin:8-jdk

RUN apt-get update && apt-get install -y --no-install-recommends \
    wget \
    tar \
    netcat-openbsd \
 && rm -rf /var/lib/apt/lists/*

# =========================
# LANGUAGE
# =========================
ENV LANG=C.UTF-8
ENV LC_ALL=C.UTF-8
ENV JAVA_TOOL_OPTIONS="-Dfile.encoding=UTF-8"
ENV PYTHONIOENCODING=utf-8

# =========================
# Zookeeper
# =========================
ENV ZK_HOME=/opt/zookeeper
ENV PATH=$PATH:$ZK_HOME/bin

COPY zookeeper/resources/apache-zookeeper-3.7.0-bin.tar.gz /tmp/

RUN mkdir -p /opt \
 && tar -xzf /tmp/apache-zookeeper-3.7.0-bin.tar.gz -C /opt \
 && mv /opt/apache-zookeeper-3.7.0-bin /opt/zookeeper \
 && mkdir -p /opt/zookeeper/data \
 && cp /opt/zookeeper/conf/zoo_sample.cfg /opt/zookeeper/conf/zoo.cfg \
 && rm -f /tmp/apache-zookeeper-3.7.0-bin.tar.gz

COPY zookeeper/init/start-zookeeper.sh /opt/start-zookeeper.sh
RUN chmod +x /opt/start-zookeeper.sh

WORKDIR $ZK_HOME

CMD ["/opt/start-zookeeper.sh"]
