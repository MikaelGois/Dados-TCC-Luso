algoritmo "T2 - media de tres notas"
var
   n1, n2, n3, media: real
inicio
   leia(n1)
   leia(n2)
   leia(n3)
   media <- (n1 + n2 + n3) / 3

   se media >= 6 entao
      escreval("aprovado")
   senao
      se media >= 4 entao
         escreval("recuperacao")
      senao
         escreval("reprovado")
      fimse
   fimse
fimalgoritmo
