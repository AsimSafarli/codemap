package com.example.notes.data

import com.example.notes.domain.Note

class NoteRepository {
    private val notes = mutableListOf<Note>()
    fun all(): List<Note> = notes
    fun add(note: Note) { notes += note }
}
