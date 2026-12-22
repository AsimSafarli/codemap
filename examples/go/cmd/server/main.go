package main

import (
	"log"
	"net/http"

	"github.com/example/notes/internal/api"
	"github.com/example/notes/internal/store"
)

func main() {
	s := store.New()
	log.Fatal(http.ListenAndServe(":8080", api.Routes(s)))
}
