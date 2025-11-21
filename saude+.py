# Lista para armazenar os pacientes (dicionários)
pacientes = []

def cadastrar_paciente():
    print("\n--- CADASTRAR PACIENTE ---")
    nome = input("Nome do paciente: ")
    
    # Tratamento de erro para idade (número inteiro)
    while True:
        try:
            idade = int(input("Idade: "))
            if idade < 0:
                print("A idade não pode ser negativa.")
            else:
                break
        except ValueError:
            print("Erro: Por favor, digite um número válido para a idade.")
            
    telefone = input("Telefone: ")
    
    # dicionário do paciente
    paciente = {
        "nome": nome,
        "idade": idade,
        "telefone": telefone
    }
    
    # Adicionando à lista principal
    pacientes.append(paciente)
    print("Paciente cadastrado com sucesso!")

def ver_estatisticas():
    print("\n--- ESTATÍSTICAS ---")
    total = len(pacientes)
    
    if total == 0:
        print("Nenhum paciente cadastrado ainda.")
        return

    soma_idades = sum(p["idade"] for p in pacientes)
    media_idade = soma_idades / total
    
    # Encontrando o mais novo e o mais velho usando key lambda
    mais_novo = min(pacientes, key=lambda x: x["idade"])
    mais_velho = max(pacientes, key=lambda x: x["idade"])
    
    print(f"Número total de pacientes: {total}")
    print(f"Idade média dos pacientes: {media_idade:.1f} anos")
    print(f"Paciente mais novo: {mais_novo['nome']} ({mais_novo['idade']} anos)")
    print(f"Paciente mais velho: {mais_velho['nome']} ({mais_velho['idade']} anos)")

def buscar_paciente():
    print("\n--- BUSCAR PACIENTE ---")
    if not pacientes:
        print("Não há pacientes cadastrados.")
        return
        
    nome_busca = input("Digite o nome para buscar: ").lower()
    encontrado = False
    
    for p in pacientes:
        if nome_busca in p["nome"].lower():
            print(f"Encontrado: Nome: {p['nome']} | Idade: {p['idade']} | Tel: {p['telefone']}")
            encontrado = True
    
    if not encontrado:
        print("Paciente não encontrado.")

def listar_todos():
    print("\n--- LISTA GERAL ---")
    if not pacientes:
        print("Nenhum paciente cadastrado.")
    else:
        for p in pacientes:
            print(f"Nome: {p['nome']:<20} | Idade: {p['idade']:<3} | Tel: {p['telefone']}")

# Loop Principal do Menu
while True:
    print("\n=== SISTEMA CLÍNICA VIDA+ ===")
    print("1. Cadastrar paciente")
    print("2. Ver estatísticas")
    print("3. Buscar paciente")
    print("4. Listar todos os pacientes")
    print("5. Sair")
    
    opcao = input("Escolha uma opção: ")
    
    if opcao == "1":
        cadastrar_paciente()
    elif opcao == "2":
        ver_estatisticas()
    elif opcao == "3":
        buscar_paciente()
    elif opcao == "4":
        listar_todos()
    elif opcao == "5":
        print("Saindo do sistema...")
        break
    else:
        print("Opção inválida! Tente novamente.")