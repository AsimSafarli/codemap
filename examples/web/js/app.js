import { loadNotes } from './storage.js'
import { el } from './dom.js'

const list = document.getElementById('notes')
for (const n of loadNotes()) list.append(el('li', n.text))
