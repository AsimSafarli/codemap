notes_add() { echo "$1" >> "$NOTES_FILE"; }
notes_list() { nl -w2 -s'. ' "$NOTES_FILE" 2>/dev/null || true; }
