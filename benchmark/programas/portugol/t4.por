programa
{
    // T4 - maior e menor de uma sequencia
    // Indices a partir de 0, como na Luso.
    funcao inicio()
    {
        inteiro n, i, maior, menor
        inteiro valores[100]

        leia(n)
        para (i = 0; i < n; i++) {
            leia(valores[i])
        }

        maior = valores[0]
        menor = valores[0]
        para (i = 1; i < n; i++) {
            se (valores[i] > maior) {
                maior = valores[i]
            }
            se (valores[i] < menor) {
                menor = valores[i]
            }
        }

        escreva(maior, "\n")
        escreva(menor, "\n")
    }
}
