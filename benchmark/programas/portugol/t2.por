programa
{
    // T2 - media de tres notas, aprovado / recuperacao / reprovado
    funcao inicio()
    {
        real n1, n2, n3, media
        leia(n1)
        leia(n2)
        leia(n3)
        media = (n1 + n2 + n3) / 3

        se (media >= 6) {
            escreva("aprovado\n")
        } senao {
            se (media >= 4) {
                escreva("recuperacao\n")
            } senao {
                escreva("reprovado\n")
            }
        }
    }
}
