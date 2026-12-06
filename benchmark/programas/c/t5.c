#include <stdio.h>

/* T5 - maximo divisor comum por funcao propria */
int mdc(int a, int b) {
    while (b != 0) {
        int r = a % b;
        a = b;
        b = r;
    }
    return a;
}

int main(void) {
    int a, b;
    scanf("%d", &a);
    scanf("%d", &b);
    printf("%d\n", mdc(a, b));
    return 0;
}
