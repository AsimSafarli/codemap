package store

import (
	"sync"

	"github.com/example/notes/internal/model"
)

type Store struct {
	mu    sync.Mutex
	notes []model.Note
}

func New() *Store { return &Store{} }

func (s *Store) All() []model.Note {
	s.mu.Lock()
	defer s.mu.Unlock()
	return s.notes
}
