#include <stdio.h>

/* T4 - maior e menor de uma sequencia */
int main(void) {
    int n, i;
    int valores[100];

    scanf("%d", &n);
    for (i = 0; i < n; i++) {
        scanf("%d", &valores[i]);
    }

    int maior = valores[0];
    int menor = valores[0];
    for (i = 1; i < n; i++) {
        if (valores[i] > maior) {
            maior = valores[i];
        }
        if (valores[i] < menor) {
            menor = valores[i];
        }
    }
    printf("%d\n", maior);
    printf("%d\n", menor);
    return 0;
}
