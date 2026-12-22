<?php
namespace App\Controllers;

use App\Repositories\NoteRepository;

class NoteController
{
    public function index(): string
    {
        return json_encode((new NoteRepository())->all());
    }
}
