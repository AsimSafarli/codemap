package com.example.notes.repo;

import com.example.notes.model.Note;
import java.util.ArrayList;
import java.util.List;

public class InMemoryNoteRepo implements NoteRepo {
    private final List<Note> notes = new ArrayList<>();
    public List<Note> all() { return notes; }
    public Note insert(String text) { Note n = new Note(notes.size() + 1, text); notes.add(n); return n; }
}
