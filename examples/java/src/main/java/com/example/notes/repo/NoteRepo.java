package com.example.notes.repo;

import com.example.notes.model.Note;
import java.util.List;

public interface NoteRepo {
    List<Note> all();
    Note insert(String text);
}
