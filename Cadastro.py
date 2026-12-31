nome = input('Bem-vinda! Digite seu nome: ')
cpf = input('Digite seu CPF para darmos continuidade: ')

while True:
    senha = input('Crie uma senha forte: ')
    repetir = input('Repita a senha: ')

    if len(senha) < 6:
        print('A senha precisa ter pelo menos 6 caracteres.')
    elif senha != repetir:
        print('As senhas não são iguais. Tente de novo.')
    else:
        break

print(f'Cadastro concluído! Seja bem-vinda, {nome}.')