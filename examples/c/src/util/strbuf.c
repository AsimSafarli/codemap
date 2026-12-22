#include <string.h>
#include "strbuf.h"

void strbuf_copy(char *dst, const char *src, size_t n) {
    strncpy(dst, src, n - 1);
    dst[n - 1] = '\0';
}
