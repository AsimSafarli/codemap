#include <stdio.h>
#include "notes.h"

int main(int argc, char **argv) {
    for (int i = 1; i < argc; i++) notes_add(argv[i]);
    notes_print();
    return 0;
}
