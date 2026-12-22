#include <stdio.h>
#include <string.h>
#include "notes.h"
#include "util/strbuf.h"

static note_t notes[64];
static int count;

int notes_add(const char *text) {
    notes[count].id = count + 1;
    strbuf_copy(notes[count].text, text, sizeof notes[count].text);
    return ++count;
}

void notes_print(void) {
    for (int i = 0; i < count; i++) printf("%d %s\n", notes[i].id, notes[i].text);
}
