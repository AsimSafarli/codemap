using Notes.Models;

namespace Notes.Services;

public class NoteService
{
    private readonly List<Note> _notes = new();
    public IReadOnlyList<Note> All() => _notes;
    public Note Add(string text) { var n = new Note(_notes.Count + 1, text); _notes.Add(n); return n; }
}
