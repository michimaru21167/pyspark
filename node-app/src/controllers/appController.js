const eventService = require('../services/eventService')

exports.login = async (req, res) => {
  await eventService.send('login')
  res.send('ログインしました')
}

exports.addCart = async (req, res) => {
  await eventService.send('add_cart')
  res.send('カートに入りました')
}

exports.done = async (req, res) => {
  await eventService.send('check_cart')
  res.send('お買い上げどうも')
}
