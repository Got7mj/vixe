# ============================================
# Sistema de Assistência Técnica de Informática
# ============================================

# Listas para armazenar os dados
clientes = []
funcionarios = []
equipamentos = []
ordens_servico = []
visitas_tecnicas = []
contas_receber = []
contas_pagar = []

# ----------------------------
# Funções - RF01: Manter Cliente
# ----------------------------
def cadastrar_cliente():
    cliente = {}
    cliente['id'] = len(clientes) + 1
    cliente['nome'] = input("Nome do cliente: ")
    cliente['telefone'] = input("Telefone: ")
    cliente['email'] = input("Email: ")
    clientes.append(cliente)
    print("Cliente cadastrado com sucesso!\n")

def consultar_cliente():
    for c in clientes:
        print(c)
    print()

def alterar_cliente():
    id_c = int(input("Digite o ID do cliente que deseja alterar: "))
    for c in clientes:
        if c['id'] == id_c:
            c['nome'] = input("Novo nome: ")
            c['telefone'] = input("Novo telefone: ")
            c['email'] = input("Novo email: ")
            print("Cliente alterado com sucesso!\n")
            return
    print("Cliente não encontrado.\n")

def excluir_cliente():
    id_c = int(input("Digite o ID do cliente que deseja excluir: "))
    global clientes
    clientes = [c for c in clientes if c['id'] != id_c]
    print("Cliente excluído com sucesso!\n")

# ----------------------------
# Funções - RF02: Manter Funcionário
# ----------------------------
def cadastrar_funcionario():
    f = {}
    f['id'] = len(funcionarios) + 1
    f['nome'] = input("Nome do funcionário: ")
    f['cargo'] = input("Cargo: ")
    funcionarios.append(f)
    print("Funcionário cadastrado com sucesso!\n")

def consultar_funcionario():
    for f in funcionarios:
        print(f)
    print()

def alterar_funcionario():
    id_f = int(input("Digite o ID do funcionário que deseja alterar: "))
    for f in funcionarios:
        if f['id'] == id_f:
            f['nome'] = input("Novo nome: ")
            f['cargo'] = input("Novo cargo: ")
            print("Funcionário alterado com sucesso!\n")
            return
    print("Funcionário não encontrado.\n")

def excluir_funcionario():
    id_f = int(input("Digite o ID do funcionário que deseja excluir: "))
    global funcionarios
    funcionarios = [f for f in funcionarios if f['id'] != id_f]
    print("Funcionário excluído com sucesso!\n")

# ----------------------------
# Funções - RF03: Manter Ordem de Serviço
# ----------------------------
def abrir_ordem_servico():
    o = {}
    o['id'] = len(ordens_servico) + 1
    o['cliente_id'] = int(input("ID do cliente: "))
    o['funcionario_id'] = int(input("ID do técnico: "))
    o['equipamento'] = input("Equipamento: ")
    o['descricao'] = input("Descrição do serviço: ")
    o['status'] = "Aberta"
    ordens_servico.append(o)
    print("Ordem de serviço aberta com sucesso!\n")

def consultar_ordem():
    for o in ordens_servico:
        print(o)
    print()

def encerrar_ordem():
    id_o = int(input("ID da ordem a encerrar: "))
    for o in ordens_servico:
        if o['id'] == id_o:
            o['status'] = "Encerrada"
            print("Ordem encerrada!\n")
            return
    print("Ordem não encontrada.\n")

# ----------------------------
# Funções - RF04: Manter Equipamento
# ----------------------------
def cadastrar_equipamento():
    e = {}
    e['id'] = len(equipamentos) + 1
    e['nome'] = input("Nome do equipamento: ")
    e['marca'] = input("Marca: ")
    equipamentos.append(e)
    print("Equipamento cadastrado com sucesso!\n")

def consultar_equipamento():
    for e in equipamentos:
        print(e)
    print()

def excluir_equipamento():
    id_e = int(input("ID do equipamento que deseja excluir: "))
    global equipamentos
    equipamentos = [e for e in equipamentos if e['id'] != id_e]
    print("Equipamento excluído com sucesso!\n")

# ----------------------------
# Funções - RF05: Agendar Visitas Técnicas
# ----------------------------
def agendar_visita():
    v = {}
    v['id'] = len(visitas_tecnicas) + 1
    v['ordem_id'] = int(input("ID da ordem de serviço: "))
    v['data'] = input("Data da visita (dd/mm/aaaa): ")
    v['tecnico_id'] = int(input("ID do técnico responsável: "))
    visitas_tecnicas.append(v)
    print("Visita técnica agendada!\n")

def consultar_visitas():
    for v in visitas_tecnicas:
        print(v)
    print()

# ----------------------------
# Funções - RF06: Registrar Conta a Receber
# ----------------------------
def registrar_conta_receber():
    c = {}
    c['id'] = len(contas_receber) + 1
    c['cliente_id'] = int(input("ID do cliente: "))
    c['valor'] = float(input("Valor a receber: "))
    c['vencimento'] = input("Data de vencimento (dd/mm/aaaa): ")
    c['status'] = "Aberta"
    contas_receber.append(c)
    print("Conta a receber registrada!\n")

# ----------------------------
# Funções - RF07: Pagar Contas
# ----------------------------
def registrar_conta_pagar():
    p = {}
    p['id'] = len(contas_pagar) + 1
    p['descricao'] = input("Descrição da conta: ")
    p['valor'] = float(input("Valor: "))
    p['vencimento'] = input("Data de vencimento (dd/mm/aaaa): ")
    p['status'] = "Aberta"
    contas_pagar.append(p)
    print("Conta a pagar registrada!\n")

def pagar_conta():
    id_p = int(input("ID da conta a pagar: "))
    for p in contas_pagar:
        if p['id'] == id_p:
            p['status'] = "Paga"
            print("Conta paga com sucesso!\n")
            return
    print("Conta não encontrada.\n")

# ----------------------------
# Menu principal
# ----------------------------
def menu():
    while True:
        print("=== Sistema Assistência Técnica ===")
        print("1. Cadastrar Cliente")
        print("2. Consultar Clientes")
        print("3. Alterar Cliente")
        print("4. Excluir Cliente")
        print("5. Cadastrar Funcionário")
        print("6. Consultar Funcionários")
        print("7. Alterar Funcionário")
        print("8. Excluir Funcionário")
        print("9. Abrir Ordem de Serviço")
        print("10. Consultar Ordens de Serviço")
        print("11. Encerrar Ordem de Serviço")
        print("12. Cadastrar Equipamento")
        print("13. Consultar Equipamentos")
        print("14. Excluir Equipamento")
        print("15. Agendar Visita Técnica")
        print("16. Consultar Visitas Técnicas")
        print("17. Registrar Conta a Receber")
        print("18. Registrar Conta a Pagar")
        print("19. Pagar Conta")
        print("0. Sair")
        
        escolha = input("Escolha uma opção: ")
        
        if escolha == "1": cadastrar_cliente()
        elif escolha == "2": consultar_cliente()
        elif escolha == "3": alterar_cliente()
        elif escolha == "4": excluir_cliente()
        elif escolha == "5": cadastrar_funcionario()
        elif escolha == "6": consultar_funcionario()
        elif escolha == "7": alterar_funcionario()
        elif escolha == "8": excluir_funcionario()
        elif escolha == "9": abrir_ordem_servico()
        elif escolha == "10": consultar_ordem()
        elif escolha == "11": encerrar_ordem()
        elif escolha == "12": cadastrar_equipamento()
        elif escolha == "13": consultar_equipamento()
        elif escolha == "14": excluir_equipamento()
        elif escolha == "15": agendar_visita()
        elif escolha == "16": consultar_visitas()
        elif escolha == "17": registrar_conta_receber()
        elif escolha == "18": registrar_conta_pagar()
        elif escolha == "19": pagar_conta()
        elif escolha == "0": break
        else: print("Opção inválida!\n")

# ----------------------------
# Executar sistema
# ----------------------------
if __name__ == "__main__":
    menu()
