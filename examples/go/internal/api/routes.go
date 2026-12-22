package api

import (
	"encoding/json"
	"net/http"

	"github.com/example/notes/internal/store"
)

func Routes(s *store.Store) http.Handler {
	mux := http.NewServeMux()
	mux.HandleFunc("GET /notes", func(w http.ResponseWriter, r *http.Request) {
		json.NewEncoder(w).Encode(s.All())
	})
	return mux
}
