import type { Note } from './note.types.js'

const notes: Note[] = []
export const notesRepo = {
  all: () => notes,
  insert: (text: string) => { const n = { id: notes.length + 1, text }; notes.push(n); return n },
}
