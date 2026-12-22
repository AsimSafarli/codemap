from .models import Note

_notes: list[Note] = []


def all_notes() -> list[Note]:
    return _notes


def insert(text: str) -> Note:
    note = Note(id=len(_notes) + 1, text=text)
    _notes.append(note)
    return note
