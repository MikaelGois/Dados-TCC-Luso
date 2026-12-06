#include <stdio.h>

/* T6 - dois contadores independentes
   C nao tem classes: o equivalente e uma struct com as funcoes que operam sobre ela. */
typedef struct {
    int valor;
} Contador;

void contador_iniciar(Contador *c, int inicio) {
    c->valor = inicio;
}

void contador_incrementar(Contador *c) {
    c->valor = c->valor + 1;
}

int contador_obter(Contador *c) {
    return c->valor;
}

int main(void) {
    Contador c1, c2;

    contador_iniciar(&c1, 0);
    contador_incrementar(&c1);
    printf("%d\n", contador_obter(&c1));
    contador_incrementar(&c1);
    printf("%d\n", contador_obter(&c1));

    contador_iniciar(&c2, 10);
    printf("%d\n", contador_obter(&c2));
    return 0;
}
