# 16/09/2025
# Estudante EngSw

# Sistema simples de cadastro


# Função para armazenas usuários
usuarios = {} # Cria um dicionário vazio que receberá valor mais tarde

# Função para adicionar usuários
def adicionar_usuario(): # def cria uma função
    nome = input("Entre com o nome e sobrenome:")
    idade = int(input("Entre com a idade:"))
    usuarios[nome] = idade # atribuição de valor ao dicionário (usuarios)
    print(f"Usuário {nome} Adicionado!")


# Função para listar usuários
def listar_usuarios(): # mostrar os usuários cadastrados
    if usuarios: # O dicionário tem algum usuário dentro?
        print("\nUsuários Cadastrados:  ")
        for nome, idade in usuarios.items(): # O for in percorre o dicionário, buscando pares (nome -> chave, idade -> valor)
            print(f"- {nome}: {idade} anos") # - Maria : 30 anos
    else:
        print("\nNenhum usuário cadastrado.")

# Função para remover o usuário

def remover_usuario():
    nome = input("digite o nome do usuário para remover:    ")
    if nome in usuarios: # SE o nome dado na entrada estiver no dicionário, completa o bloco if
        del usuarios[nome] # remove o usuário
        print(f"Usuário {nome} removido!")
    else: # SE NÃO  :
        print("Usuário não encontrado.")


# Loop principal do Menu
while True:
    print("\n===== MENU =====")
    print("1 - Adicionar usuário")
    print("2 - Listar usuários")
    print("3 - Remover usuário")
    print("4 - Sair")
    Escolha =  input("Escolha um número: ")

    if Escolha == "1":
        adicionar_usuario()
    elif Escolha == "2":
        listar_usuarios()
    elif Escolha == "3":
        remover_usuario()
    elif Escolha == "4":
        print("Saindo do sistema...")
        break
    else:
        print("Opção inválida. Tente novamente.")

