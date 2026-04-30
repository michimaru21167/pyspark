const kafkaClient = require('../clients/kafkaClient')

async function send(action) {
  await kafkaClient.producer.send({
    topic: 'pyspark-topic3',
    messages: [{
      value: JSON.stringify({
        name: `yuki_${Date.now()}`,
        action,
        sendtime: Date.now()
      })
    }]
  })
}

module.exports = { send }
