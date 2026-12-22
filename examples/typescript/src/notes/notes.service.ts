import { notesRepo } from './notes.repo.js'
import type { Note } from './note.types.js'

export const listNotes = (): Note[] => notesRepo.all()
export const addNote = (text: string): Note => notesRepo.insert(text)
