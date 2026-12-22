use crate::model::Note;

#[derive(Default)]
pub struct MemoryStore {
    notes: Vec<Note>,
}

impl MemoryStore {
    pub fn add(&mut self, text: &str) {
        let id = self.notes.len() + 1;
        self.notes.push(Note { id, text: text.into() });
    }
    pub fn all(&self) -> &[Note] {
        &self.notes
    }
}
