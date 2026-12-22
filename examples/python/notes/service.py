from notes.models import Note
from notes import repo


def list_notes() -> list[Note]:
    return repo.all_notes()


def add_note(text: str) -> Note:
    return repo.insert(text)
