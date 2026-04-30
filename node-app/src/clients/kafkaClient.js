const { Kafka } = require('kafkajs')

const kafka = new Kafka({
  clientId: 'my-app',
  brokers: ['kafka:9092']
})

const producer = kafka.producer()

async function init() {
  await producer.connect()
}

init()

module.exports = {
  producer
}
