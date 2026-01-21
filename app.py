import os

restaurantes = [{'nome':'Herança & Sabor', 'categoria': 'Pizzaria' , 'ativo': False },
                {'nome': 'Oishii Place', 'categoria': 'Japonesa', 'ativo': True},
                {'nome': 'Roma Cucina', 'categoria': 'Italiano', 'ativo': True}] 

 
def exibir_nome_do_programa():
        print ('''
    ░██████╗░█████╗░██████╗░░█████╗░██████╗░  ███████╗██╗░░██╗██████╗░██████╗░███████╗░██████╗░██████╗
    ██╔════╝██╔══██╗██╔══██╗██╔══██╗██╔══██╗  ██╔════╝╚██╗██╔╝██╔══██╗██╔══██╗██╔════╝██╔════╝██╔════╝
    ╚█████╗░███████║██████╦╝██║░░██║██████╔╝  █████╗░░░╚███╔╝░██████╔╝██████╔╝█████╗░░╚█████╗░╚█████╗░
    ░╚═══██╗██╔══██║██╔══██╗██║░░██║██╔══██╗  ██╔══╝░░░██╔██╗░██╔═══╝░██╔══██╗██╔══╝░░░╚═══██╗░╚═══██╗
    ██████╔╝██║░░██║██████╦╝╚█████╔╝██║░░██║  ███████╗██╔╝╚██╗██║░░░░░██║░░██║███████╗██████╔╝██████╔╝
    ╚═════╝░╚═╝░░╚═╝╚═════╝░░╚════╝░╚═╝░░╚═╝  ╚══════╝╚═╝░░╚═╝╚═╝░░░░░╚═╝░░╚═╝╚══════╝╚═════╝░╚═════╝░
        ''')




def conceder_opcoes_ao_usuario():
    print ('1. Cadastrar restaurante')
    print ('2. Listar restaurantes')
    print ('3. Alternar estado do restaurante')
    print ('4. Sair\n')

def opcao_invalida():
    print('Opção inválida!\n')
    voltar_ao_menu_principal()

def textos_incio(texto):
    os.system('cls')
    linha = '*' * (len(texto))
    print(linha)
    print(texto)
    print(linha)
    print()

def voltar_ao_menu_principal():
     input('\nDigite uma tecla para voltar ao menu principal ')
     main()

def finalizar_app():
    textos_incio('Sessão encerrada')


def cadastrar_novo_restaurante():
     textos_incio('Cadastro de novos restaurantes')
     nome_do_restaurante = input('Digite o nome do restaurante que deseja cadastrar: ')
     categoria = input(f'Digite o nome da categoria do restaurante {nome_do_restaurante}: ')
     dados_do_restaurante = {'nome':nome_do_restaurante, 'categoria': categoria, 'ativo':False }
     restaurantes.append(dados_do_restaurante)
     print(f'O restaurante {nome_do_restaurante} foi cadastrado com sucesso!')
     voltar_ao_menu_principal()


def listar_restaurante():
    textos_incio('Listando os restaurantes')

    print(f'{'Nome do restaurante'.ljust(22)} | {'categoria'.ljust(20)} | Status') 
    for restaurante in restaurantes:
        nome_restaurante = restaurante['nome']
        categoria = restaurante['categoria']
        ativo = 'Ativado' if restaurante['ativo'] else 'Desativado'
        print(f'- {nome_restaurante.ljust(20)} | {categoria.ljust(20)} | {ativo}')                  
 
    voltar_ao_menu_principal()

def alternar_estado_restaurante():
    textos_incio('alterando estado do restaurante')
    nome_restaurante = input('Digite o nome do restaurante que seja alterar o estado: ')
    restaurante_encontrado = False 

    for restaurante in restaurantes:
        if nome_restaurante == restaurante['nome']:
            restaurante_encontrado = True 
            restaurante['ativo'] = not restaurante ['ativo']
            mensagem = f'O restaurante {nome_restaurante} foi ativado com sucesso!' if restaurante['ativo'] else f'O restaurante {nome_restaurante} foi desativado com sucesso!'
            print(mensagem)
    if not restaurante_encontrado:
        print('O restaurante não foi encontrado')     
       
    voltar_ao_menu_principal()
     

def opcao_escolhida_do_usuario():
        try:
            opcao_escolhida = int(input('Escolha uma opção: '))
            # opcao_escolhida = int(opcao_escolhida) 

            if opcao_escolhida == 1:
                cadastrar_novo_restaurante()
            elif opcao_escolhida == 2:
                 listar_restaurante()
            elif opcao_escolhida == 3:
                 alternar_estado_restaurante()
            elif opcao_escolhida == 4:
                finalizar_app()    
            else:
                opcao_invalida()
        except:
             opcao_invalida()


def main():
    os.system('cls')
    exibir_nome_do_programa()                   # atribuir função de main()
    conceder_opcoes_ao_usuario()
    opcao_escolhida_do_usuario()
    

if __name__ == '__main__':                      # criar main()
    main()


         