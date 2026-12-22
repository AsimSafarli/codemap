import '../models/note.dart';

class NoteRepository {
  final _notes = <Note>[Note(1, 'hello')];
  List<Note> all() => _notes;
}
