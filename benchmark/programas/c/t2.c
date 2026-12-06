#include <stdio.h>

/* T2 - media de tres notas, aprovado / recuperacao / reprovado */
int main(void) {
    double n1, n2, n3, media;
    scanf("%lf", &n1);
    scanf("%lf", &n2);
    scanf("%lf", &n3);
    media = (n1 + n2 + n3) / 3;

    if (media >= 6) {
        printf("aprovado\n");
    } else if (media >= 4) {
        printf("recuperacao\n");
    } else {
        printf("reprovado\n");
    }
    return 0;
}
