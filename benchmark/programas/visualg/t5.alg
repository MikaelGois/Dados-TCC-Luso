algoritmo "T5 - maximo divisor comum"
var
   a, b: inteiro

funcao mdc(x, y: inteiro): inteiro
var
   r: inteiro
inicio
   enquanto y <> 0 faca
      r <- x mod y
      x <- y
      y <- r
   fimenquanto
   retorne x
fimfuncao

inicio
   leia(a)
   leia(b)
   escreval(mdc(a, b))
fimalgoritmo
