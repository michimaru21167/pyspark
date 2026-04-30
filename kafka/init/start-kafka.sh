#!/bin/bash
set -e

echo "Waiting for Zookeeper..."

until nc -z zookeeper 2181; do
  sleep 2
done

echo "Zookeeper is ready"

KAFKA_CONFIG=/opt/kafka/config/server.properties

# listeners
grep -q "^listeners=" $KAFKA_CONFIG && \
  sed -i 's|^listeners=.*|listeners=PLAINTEXT://:9092|' $KAFKA_CONFIG || \
  echo "listeners=PLAINTEXT://:9092" >> $KAFKA_CONFIG

# advertised.listeners
grep -q "^advertised.listeners=" $KAFKA_CONFIG && \
  sed -i 's|^advertised.listeners=.*|advertised.listeners=PLAINTEXT://kafka:9092|' $KAFKA_CONFIG || \
  echo "advertised.listeners=PLAINTEXT://kafka:9092" >> $KAFKA_CONFIG

# zookeeper
grep -q "^zookeeper.connect=" $KAFKA_CONFIG && \
  sed -i 's|^zookeeper.connect=.*|zookeeper.connect=zookeeper:2181|' $KAFKA_CONFIG || \
  echo "zookeeper.connect=zookeeper:2181" >> $KAFKA_CONFIG

echo "Starting Kafka..."

exec /opt/kafka/bin/kafka-server-start.sh $KAFKA_CONFIG
