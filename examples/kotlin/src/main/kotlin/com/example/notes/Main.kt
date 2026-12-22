package com.example.notes

import com.example.notes.data.NoteRepository
import com.example.notes.domain.Note

fun main() {
    val repo = NoteRepository()
    repo.add(Note(1, "hello"))
    println(repo.all())
}
