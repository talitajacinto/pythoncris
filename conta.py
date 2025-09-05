class ContaBancária:
    def __init__(self, titular, saldo_inicial=0):
        
        self.titular = titular
        self.saldo = saldo_inicial

    
    def depositar(self, valor):
        if valor > 0:
            self.saldo += valor
            print(f"Depósito de R${valor:.2f} realizado com sucesso!")
        else:
            print("O valor do depósito deve ser positivo.")

   
    def sacar(self, valor):
        if valor > 0 and valor <= self.saldo:
            self.saldo -= valor
            print(f"Saque de R${valor:.2f} realizado com sucesso!")
        elif valor > self.saldo:
            print("Saldo insuficiente para realizar o saque.")
        else:
            print("O valor do saque deve ser positivo.")

   
    def mostrar_saldo(self):
        print(f"Saldo atual da conta de {self.titular}: R${self.saldo:.2f}")


conta1 = ContaBancária("Maria", 1000)


conta1.mostrar_saldo()


conta1.depositar(500)


conta1.sacar(200)


conta1.mostrar_saldo()