#include <stdio.h>

/* T3 - soma de 1 ate n */
int main(void) {
    int n, i, soma = 0;
    scanf("%d", &n);
    for (i = 1; i <= n; i++) {
        soma = soma + i;
    }
    printf("%d\n", soma);
    return 0;
}
