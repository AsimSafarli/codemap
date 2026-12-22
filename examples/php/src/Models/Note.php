<?php
namespace App\Models;

class Note
{
    public function __construct(public int $id, public string $text) {}
}
