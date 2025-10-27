import json
from tabulate import tabulate

# =============================
# Listas para armazenar os dados
# =============================
clientes = []
funcionarios = []
equipamentos = []
ordens_servico = []
visitas_tecnicas = []
contas_receber = []
contas_pagar = []

# =============================
# Funções de Persistência
# =============================
def salvar_dados():
    dados = {
        "clientes": clientes,
        "funcionarios": funcionarios,
        "equipamentos": equipamentos,
        "ordens_servico": ordens_servico,
        "visitas_tecnicas": visitas_tecnicas,
        "contas_receber": contas_receber,
        "contas_pagar": contas_pagar
    }
    with open("dados.json", "w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False, indent=4)

def carregar_dados():
    global clientes, funcionarios, equipamentos, ordens_servico, visitas_tecnicas, contas_receber, contas_pagar
    try:
        with open("dados.json", "r", encoding="utf-8") as f:
            dados = json.load(f)
            clientes = dados["clientes"]
            funcionarios = dados["funcionarios"]
            equipamentos = dados["equipamentos"]
            ordens_servico = dados["ordens_servico"]
            visitas_tecnicas = dados["visitas_tecnicas"]
            contas_receber = dados["contas_receber"]
            contas_pagar = dados["contas_pagar"]
    except FileNotFoundError:
        pass

# =============================
# Funções - Clientes
# =============================
def cadastrar_cliente():
    nome = input("Nome do cliente: ").strip()
    if not nome:
        print("Nome obrigatório!\n")
        return
    telefone = input("Telefone: ").strip()
    email = input("Email: ").strip()
    cliente = {
        "id": len(clientes) + 1,
        "nome": nome,
        "telefone": telefone,
        "email": email
    }
    clientes.append(cliente)
    print("Cliente cadastrado com sucesso!\n")

def consultar_cliente():
    if not clientes:
        print("Nenhum cliente cadastrado.\n")
        return
    print(tabulate(clientes, headers="keys", tablefmt="grid"))
    print()

def alterar_cliente():
    if not clientes:
        print("Nenhum cliente cadastrado.\n")
        return
    try:
        id_c = int(input("ID do cliente que deseja alterar: "))
    except ValueError:
        print("ID inválido!\n")
        return
    for c in clientes:
        if c["id"] == id_c:
            nome = input(f"Novo nome [{c['nome']}]: ").strip() or c['nome']
            telefone = input(f"Novo telefone [{c['telefone']}]: ").strip() or c['telefone']
            email = input(f"Novo email [{c['email']}]: ").strip() or c['email']
            c["nome"], c["telefone"], c["email"] = nome, telefone, email
            print("Cliente alterado com sucesso!\n")
            return
    print("Cliente não encontrado.\n")

def excluir_cliente():
    if not clientes:
        print("Nenhum cliente cadastrado.\n")
        return
    try:
        id_c = int(input("ID do cliente que deseja excluir: "))
    except ValueError:
        print("ID inválido!\n")
        return
    global clientes
    clientes = [c for c in clientes if c["id"] != id_c]
    print("Cliente excluído com sucesso!\n")

# =============================
# Funções - Funcionários
# =============================
def cadastrar_funcionario():
    nome = input("Nome do funcionário: ").strip()
    if not nome:
        print("Nome obrigatório!\n")
        return
    cargo = input("Cargo: ").strip()
    f = {
        "id": len(funcionarios) + 1,
        "nome": nome,
        "cargo": cargo
    }
    funcionarios.append(f)
    print("Funcionário cadastrado com sucesso!\n")

def consultar_funcionario():
    if not funcionarios:
        print("Nenhum funcionário cadastrado.\n")
        return
    print(tabulate(funcionarios, headers="keys", tablefmt="grid"))
    print()

def alterar_funcionario():
    if not funcionarios:
        print("Nenhum funcionário cadastrado.\n")
        return
    try:
        id_f = int(input("ID do funcionário que deseja alterar: "))
    except ValueError:
        print("ID inválido!\n")
        return
    for f in funcionarios:
        if f["id"] == id_f:
            nome = input(f"Novo nome [{f['nome']}]: ").strip() or f['nome']
            cargo = input(f"Novo cargo [{f['cargo']}]: ").strip() or f['cargo']
            f["nome"], f["cargo"] = nome, cargo
            print("Funcionário alterado com sucesso!\n")
            return
    print("Funcionário não encontrado.\n")

def excluir_funcionario():
    if not funcionarios:
        print("Nenhum funcionário cadastrado.\n")
        return
    try:
        id_f = int(input("ID do funcionário que deseja excluir: "))
    except ValueError:
        print("ID inválido!\n")
        return
    global funcionarios
    funcionarios = [f for f in funcionarios if f["id"] != id_f]
    print("Funcionário excluído com sucesso!\n")

# =============================
# Menu Principal com Submenus
# =============================
def menu_cliente():
    while True:
        print("=== Menu Cliente ===")
        print("1. Cadastrar Cliente")
        print("2. Consultar Clientes")
        print("3. Alterar Cliente")
        print("4. Excluir Cliente")
        print("0. Voltar")
        escolha = input("Escolha: ")
        if escolha == "1": cadastrar_cliente()
        elif escolha == "2": consultar_cliente()
        elif escolha == "3": alterar_cliente()
        elif escolha == "4": excluir_cliente()
        elif escolha == "0": break
        else: print("Opção inválida!\n")

def menu_funcionario():
    while True:
        print("=== Menu Funcionário ===")
        print("1. Cadastrar Funcionário")
        print("2. Consultar Funcionários")
        print("3. Alterar Funcionário")
        print("4. Excluir Funcionário")
        print("0. Voltar")
        escolha = input("Escolha: ")
        if escolha == "1": cadastrar_funcionario()
        elif escolha == "2": consultar_funcionario()
        elif escolha == "3": alterar_funcionario()
        elif escolha == "4": excluir_funcionario()
        elif escolha == "0": break
        else: print("Opção inválida!\n")

def menu_principal():
    carregar_dados()
    while True:
        print("=== Sistema Assistência Técnica ===")
        print("1. Menu Cliente")
        print("2. Menu Funcionário")
        print("0. Sair")
        escolha = input("Escolha: ")
        if escolha == "1": menu_cliente()
        elif escolha == "2": menu_funcionario()
        elif escolha == "0":
            salvar_dados()
            print("Dados salvos. Saindo do sistema...")
            break
        else: print("Opção inválida!\n")

# =============================
# Executar Sistema
# =============================
if __name__ == "__main__":
    menu_principal()

