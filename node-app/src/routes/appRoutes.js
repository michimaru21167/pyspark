const express = require('express')
const router = express.Router()

const controller = require('../controllers/appController')

router.get('/', controller.login)
router.get('/cart', controller.addCart)
router.get('/done', controller.done)

module.exports = router
