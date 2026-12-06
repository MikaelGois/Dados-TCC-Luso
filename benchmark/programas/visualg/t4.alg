algoritmo "T4 - maior e menor de uma sequencia"
var
   n, i, maior, menor: inteiro
   valores: vetor[1..100] de inteiro
inicio
   leia(n)
   para i de 1 ate n faca
      leia(valores[i])
   fimpara

   maior <- valores[1]
   menor <- valores[1]
   para i de 2 ate n faca
      se valores[i] > maior entao
         maior <- valores[i]
      fimse
      se valores[i] < menor entao
         menor <- valores[i]
      fimse
   fimpara

   escreval(maior)
   escreval(menor)
fimalgoritmo
