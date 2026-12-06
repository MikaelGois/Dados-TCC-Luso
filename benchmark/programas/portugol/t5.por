programa
{
    // T5 - maximo divisor comum por funcao propria
    funcao inteiro mdc(inteiro x, inteiro y)
    {
        inteiro r
        enquanto (y != 0) {
            r = x % y
            x = y
            y = r
        }
        retorne x
    }

    funcao inicio()
    {
        inteiro a, b
        leia(a)
        leia(b)
        escreva(mdc(a, b), "\n")
    }
}
