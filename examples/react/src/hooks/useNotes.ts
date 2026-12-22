import { useEffect, useState } from 'react'
import { api, type Note } from '@/api/client'

export function useNotes() {
  const [notes, setNotes] = useState<Note[]>([])
  useEffect(() => { api.list().then(setNotes) }, [])
  const add = async (text: string) => setNotes([...notes, await api.create(text)])
  return { notes, add }
}
