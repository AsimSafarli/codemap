export const loadNotes = () => JSON.parse(localStorage.getItem('notes') ?? '[]')
