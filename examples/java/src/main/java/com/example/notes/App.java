package com.example.notes;

import com.example.notes.service.NoteService;
import com.example.notes.repo.InMemoryNoteRepo;

public class App {
    public static void main(String[] args) {
        NoteService service = new NoteService(new InMemoryNoteRepo());
        service.add("hello");
        System.out.println(service.all());
    }
}
