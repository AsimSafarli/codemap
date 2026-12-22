package com.example.notes.service;

import com.example.notes.model.Note;
import com.example.notes.repo.NoteRepo;
import java.util.List;

public class NoteService {
    private final NoteRepo repo;
    public NoteService(NoteRepo repo) { this.repo = repo; }
    public List<Note> all() { return repo.all(); }
    public Note add(String text) { return repo.insert(text); }
}
