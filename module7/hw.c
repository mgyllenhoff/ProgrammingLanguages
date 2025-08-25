#include <stdio.h>

#define PRINT_COUNTER() do { \
    static int counter = 1; \
    printf("%d\n", counter); \
    counter++; \
} while(0)

int main() {
    PRINT_COUNTER(); // prints 1
    PRINT_COUNTER(); // prints 2
    PRINT_COUNTER(); // prints 3
    return 0;
}