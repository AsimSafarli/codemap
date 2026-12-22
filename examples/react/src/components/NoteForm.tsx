import { useState } from 'react'

export function NoteForm({ onAdd }: { onAdd: (t: string) => void }) {
  const [text, setText] = useState('')
  return (<form onSubmit={e => { e.preventDefault(); onAdd(text); setText('') }}>
    <input value={text} onChange={e => setText(e.target.value)} /><button>Add</button>
  </form>)
}
