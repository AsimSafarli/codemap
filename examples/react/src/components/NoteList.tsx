import type { Note } from '@/api/client'

export function NoteList({ notes }: { notes: Note[] }) {
  return <ul>{notes.map(n => <li key={n.id}>{n.text}</li>)}</ul>
}
