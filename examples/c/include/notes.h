#ifndef NOTES_H
#define NOTES_H

typedef struct { int id; char text[128]; } note_t;

int notes_add(const char *text);
void notes_print(void);

#endif
