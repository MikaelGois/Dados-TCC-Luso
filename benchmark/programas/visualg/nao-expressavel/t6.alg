algoritmo "T6 - dois contadores"
// NAO EXPRESSIVEL NO VISUALG 3.0.7.0 (testado em 22/11/2026).
// A linguagem aceita registro como variavel, mas nao como tipo de parametro:
// "procedimento iniciar(var c: TContador)" devolve "O tipo de dados
// 'TCONTADOR' nao foi reconhecido", e o mesmo ocorre com o parametro por valor.
// O arquivo fica como registro do teste e nao entra na contagem.
tipo
   TContador = registro
      valor: inteiro
   fimregistro

var
   c1, c2: TContador

procedimento iniciar(var c: TContador; inicial: inteiro)
inicio
   c.valor <- inicial
fimprocedimento

procedimento incrementar(var c: TContador)
inicio
   c.valor <- c.valor + 1
fimprocedimento

funcao obter(c: TContador): inteiro
inicio
   retorne c.valor
fimfuncao

inicio
   iniciar(c1, 0)
   incrementar(c1)
   escreval(obter(c1))
   incrementar(c1)
   escreval(obter(c1))

   iniciar(c2, 10)
   escreval(obter(c2))
fimalgoritmo
