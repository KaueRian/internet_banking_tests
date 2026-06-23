# features/transferencia.feature
# language: pt
Funcionalidade: Credito na conta de destino
 Como cliente do internet banking
 Quero que o valor da transferencia seja creditado na conta de destino
 Para que o recebedor obtenha o dinheiro

 Contexto:
 Dado que a conta 1 possui saldo de 1000.00
 E que a conta 2 possui saldo de 500.00

 Cenario: Transferencia valida aumenta o saldo do destino
 Quando a conta 1 transfere 100.00 para a conta 2
 Entao a transferencia e realizada com sucesso
 E o saldo da conta 2 deve ser 600.00
