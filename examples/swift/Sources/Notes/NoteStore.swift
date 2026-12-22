final class NoteStore {
    private(set) var all: [Note] = []
    func add(_ text: String) { all.append(Note(id: all.count + 1, text: text)) }
}
