import express from 'express'
import { notesRouter } from './notes/notes.routes.js'
import { errorHandler } from './shared/error-handler.js'

export function createApp() {
  const app = express()
  app.use(express.json())
  app.use('/notes', notesRouter)
  app.use(errorHandler)
  return app
}
