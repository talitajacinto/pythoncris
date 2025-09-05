senha_correta = "12345"  
tentativas = 0

print("Bem-vindo ao sistema de segurança.")
while True:
    senha = input("Digite a senha: ")
    tentativas += 1
    
    if senha == senha_correta:
        print("Senha correta! Acesso permitido.")
        break  
    else:
        print("Senha incorreta! Tente novamente.")
        
   
    if tentativas >= 3:
        print("Você excedeu o número máximo de tentativas. Acesso negado.")
        break