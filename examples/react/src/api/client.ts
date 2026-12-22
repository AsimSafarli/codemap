export interface Note { id: number; text: string }

export const api = {
  list: (): Promise<Note[]> => fetch('/notes').then(r => r.json()),
  create: (text: string): Promise<Note> => fetch('/notes', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ text }) }).then(r => r.json()),
}
