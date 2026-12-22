import { NoteForm } from '@/components/NoteForm'
import { NoteList } from '@/components/NoteList'
import { useNotes } from '@/hooks/useNotes'

export default function App() {
  const { notes, add } = useNotes()
  return (<main><NoteForm onAdd={add} /><NoteList notes={notes} /></main>)
}
