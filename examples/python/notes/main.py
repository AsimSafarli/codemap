from fastapi import FastAPI

from .models import NoteIn
from .service import add_note, list_notes

app = FastAPI()


@app.get("/notes")
def get_notes():
    return list_notes()


@app.post("/notes", status_code=201)
def post_note(note: NoteIn):
    return add_note(note.text)
