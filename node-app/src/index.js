const express = require('express')
const app = express()

const routes = require('./routes/appRoutes')

app.use(routes)

app.listen(3000, () => {
  console.log('app started')
})
