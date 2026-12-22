<?php
namespace App\Repositories;

use App\Models\Note;

class NoteRepository
{
    public function all(): array
    {
        return [new Note(1, 'hello')];
    }
}
