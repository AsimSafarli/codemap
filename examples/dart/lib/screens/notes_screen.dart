import 'package:flutter/material.dart';
import '../data/note_repository.dart';

class NotesScreen extends StatelessWidget {
  const NotesScreen({super.key});
  @override
  Widget build(BuildContext context) {
    final notes = NoteRepository().all();
    return Scaffold(body: ListView(children: [for (final n in notes) Text(n.text)]));
  }
}
