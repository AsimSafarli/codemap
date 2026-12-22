import { Router } from 'express'
import { listNotes, addNote } from './notes.service.js'

export const notesRouter = Router()
notesRouter.get('/', (_req, res) => res.json(listNotes()))
notesRouter.post('/', (req, res) => res.status(201).json(addNote(req.body.text)))
