print('ℂ&𝔹 ℝ𝕖𝕤𝕥𝕒𝕦𝕣𝕒𝕟𝕥\n')

print('1. Cadastrar restaurante')
print('2. Listar restaurante')
print('3. Ativar restaurante')
print('4. sair\n')

opcao_escolhida = input('Escolha uma opção: ')
print(f'você escolheu a opção {opcao_escolhida}')

if opcao_escolhida == 1: 
    print('Cadastrar restaurante') 
elif opcao_escolhida == 2 :
    print('Lista resturante')
elif opcao_escolhida == 3:
    print('Ativar restaurante')
else:
    print('Encerrar programa')
