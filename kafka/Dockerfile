FROM eclipse-temurin:8-jdk

RUN apt-get update && apt-get install -y --no-install-recommends \
    wget \
    tar \
    netcat-openbsd \
 && rm -rf /var/lib/apt/lists/*

# =========================
# Kafka
# =========================
ENV KAFKA_HOME=/opt/kafka
ENV PATH=$PATH:$KAFKA_HOME/bin

# https://archive.apache.org/dist/kafka/3.0.2/kafka_2.13-3.0.2.tgz
COPY kafka/resources/kafka_2.13-3.0.2.tgz /tmp/
RUN mkdir -p /opt \
 && tar -xzf /tmp/kafka_2.13-3.0.2.tgz -C /opt \
 && mv /opt/kafka_2.13-3.0.2 /opt/kafka \
 && rm -f /tmp/kafka_2.13-3.0.2.tgz

COPY kafka/init/start-kafka.sh /opt/start-kafka.sh
RUN chmod +x /opt/start-kafka.sh

WORKDIR $KAFKA_HOME

CMD ["/opt/start-kafka.sh"]
