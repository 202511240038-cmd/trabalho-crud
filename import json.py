import json
from datetime import datetime

ARQ_CRIANCAS = "criancas_atipicas.json"
ARQ_PROFESSORAS = "professoras.json"

def carregar(arquivo):
    try:
        with open(arquivo, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def salvar(arquivo, dados):
    with open(arquivo, "w", encoding="utf-8") as f:
        json.dump(dados, f, indent=2, ensure_ascii=False)

def listar(criancas):
    if not criancas:
        print("\nNenhuma criança cadastrada.")
        return
    print("\n--- Crianças Cadastradas ---")
    for c in criancas:
        print(f"{c['id']} - {c['nome']} ({c['idade']} anos) - {c['diagnostico']}")

def cadastrar(criancas):
    print("\n--- Cadastrar Nova Criança ---")
    nome = input("Nome: ").strip()
    if not nome:
        print("Nome obrigatório.")
        return
    
    try:
        idade = int(input("Idade: "))
    except ValueError:
        print("Idade inválida.")
        return
    
    diagnostico = input("Diagnóstico: ").strip()
    necessidades = input("Necessidades específicas: ").strip()
    
    novo_id = max([c["id"] for c in criancas], default=0) + 1
    crianca = {
        "id": novo_id,
        "nome": nome,
        "idade": idade,
        "diagnostico": diagnostico,
        "necessidades": necessidades,
        "registros": [],
        "observacoes": []
    }
    criancas.append(crianca)
    salvar(ARQ_CRIANCAS, criancas)
    print(f"\n {nome} cadastrada com sucesso! ID: {novo_id}")

def buscar_crianca(criancas):
    listar(criancas)
    if not criancas:
        return None
    try:
        id_busca = int(input("\nDigite o ID da criança: "))
    except ValueError:
        print("ID inválido.")
        return None
    
    for c in criancas:
        if c["id"] == id_busca:
            return c
    print("Criança não encontrada.")
    return None

def ver_detalhes(crianca):
    print(f"\n{'='*40}")
    print(f"NOME: {crianca['nome']}")
    print(f"IDADE: {crianca['idade']} anos")
    print(f"DIAGNÓSTICO: {crianca['diagnostico']}")
    print(f"NECESSIDADES: {crianca['necessidades']}")
    
    print(f"\n--- Registros ({len(crianca.get('registros', []))}) ---")
    for i, r in enumerate(crianca.get("registros", []), 1):
        print(f"  {i}. [{r['data']}] {r['tipo']}: {r['descricao']}")
    
    print(f"\n--- Observações ({len(crianca.get('observacoes', []))}) ---")
    for i, obs in enumerate(crianca.get("observacoes", []), 1):
        print(f"  {i}. [{obs['data']}] {obs['texto']}")
    print(f"{'='*40}")

def adicionar_registro(crianca, criancas):
    print("\n--- Novo Registro ---")
    print("Tipos: evolução, comportamento, atividade, outro")
    tipo = input("Tipo: ").strip()
    descricao = input("Descrição: ").strip()
    
    if not descricao:
        print("Descrição obrigatória.")
        return
    
    registro = {
        "data": datetime.now().strftime("%d/%m/%Y %H:%M"),
        "tipo": tipo or "geral",
        "descricao": descricao
    }
    
    if "registros" not in crianca:
        crianca["registros"] = []
    
    crianca["registros"].append(registro)
    salvar(ARQ_CRIANCAS, criancas)
    print("Registro adicionado!")

def apagar_registro(crianca, criancas):
    registros = crianca.get("registros", [])
    if not registros:
        print("\nNenhum registro para apagar.")
        return
    
    print("\n--- Registros ---")
    for i, r in enumerate(registros, 1):
        print(f"  {i}. [{r['data']}] {r['tipo']}: {r['descricao']}")
    
    try:
        num = int(input("\nNúmero do registro a apagar (0 para cancelar): "))
    except ValueError:
        print("Número inválido.")
        return
    
    if num == 0:
        print("Cancelado.")
        return
    
    if 1 <= num <= len(registros):
        confirma = input(f"Confirma apagar registro {num}? (s/n): ").lower()
        if confirma == "s":
            registros.pop(num - 1)
            salvar(ARQ_CRIANCAS, criancas)
            print(" Registro apagado!")
        else:
            print("Cancelado.")
    else:
        print("Número inválido.")

def adicionar_observacao(crianca, criancas):
    print("\n--- Nova Observação ---")
    texto = input("Observação: ").strip()
    
    if not texto:
        print("Observação obrigatória.")
        return
    
    obs = {
        "data": datetime.now().strftime("%d/%m/%Y %H:%M"),
        "texto": texto
    }
    
    if "observacoes" not in crianca:
        crianca["observacoes"] = []
    
    crianca["observacoes"].append(obs)
    salvar(ARQ_CRIANCAS, criancas)
    print("Observação adicionada!")

def apagar_observacao(crianca, criancas):
    observacoes = crianca.get("observacoes", [])
    if not observacoes:
        print("\nNenhuma observação para apagar.")
        return
    
    print("\n--- Observações ---")
    for i, obs in enumerate(observacoes, 1):
        print(f"  {i}. [{obs['data']}] {obs['texto']}")
    
    try:
        num = int(input("\nNúmero da observação a apagar (0 para cancelar): "))
    except ValueError:
        print("Número inválido.")
        return
    
    if num == 0:
        print("Cancelado.")
        return
    
    if 1 <= num <= len(observacoes):
        confirma = input(f"Confirma apagar observação {num}? (s/n): ").lower()
        if confirma == "s":
            observacoes.pop(num - 1)
            salvar(ARQ_CRIANCAS, criancas)
            print("Observação apagada!")
        else:
            print("Cancelado.")
    else:
        print("Número inválido.")

def excluir_crianca(criancas):
    listar(criancas)
    if not criancas:
        return
    
    try:
        id_excluir = int(input("\nID da criança a excluir (0 para cancelar): "))
    except ValueError:
        print("ID inválido.")
        return
    
    if id_excluir == 0:
        print("Cancelado.")
        return
    
    for i, c in enumerate(criancas):
        if c["id"] == id_excluir:
            confirma = input(f"Confirma excluir {c['nome']}? (s/n): ").lower()
            if confirma == "s":
                criancas.pop(i)
                salvar(ARQ_CRIANCAS, criancas)
                print("Criança excluída!")
            else:
                print("Cancelado.")
            return
    
    print("Criança não encontrada.")

def menu_crianca(crianca, criancas):
    while True:
        print(f"\n--- {crianca['nome']} ---")
        print("1 - Ver detalhes")
        print("2 - Adicionar registro")
        print("3 - Apagar registro")
        print("4 - Adicionar observação")
        print("5 - Apagar observação")
        print("0 - Voltar ao menu principal")
        
        op = input("\nOpção: ").strip()
        
        if op == "1":
            ver_detalhes(crianca)
        elif op == "2":
            adicionar_registro(crianca, criancas)
        elif op == "3":
            apagar_registro(crianca, criancas)
        elif op == "4":
            adicionar_observacao(crianca, criancas)
        elif op == "5":
            apagar_observacao(crianca, criancas)
        elif op == "0":
            break
        else:
            print("Opção inválida.")

def cadastrar_professora(professoras):
    print("\n--- Cadastrar Professora ---")
    nome = input("Nome: ").strip()
    if not nome:
        print("Nome obrigatório.")
        return None
    
    senha = input("Crie uma senha: ").strip()
    if not senha:
        print("Senha obrigatória.")
        return None
    
    novo_id = max([p["id"] for p in professoras], default=0) + 1
    prof = {"id": novo_id, "nome": nome, "senha": senha}
    professoras.append(prof)
    salvar(ARQ_PROFESSORAS, professoras)
    print(f" Professora {nome} cadastrada! ID: {novo_id}")
    return prof

def excluir_professora(professoras):
    if not professoras:
        print("\nNenhuma professora cadastrada.")
        return
    
    print("\n--- Professoras ---")
    for p in professoras:
        print(f"{p['id']} - {p['nome']}")
    
    try:
        id_excluir = int(input("\nID da professora a excluir (0 para cancelar): "))
    except ValueError:
        print("ID inválido.")
        return
    
    if id_excluir == 0:
        print("Cancelado.")
        return
    
    for i, p in enumerate(professoras):
        if p["id"] == id_excluir:
            confirma = input(f"Confirma excluir {p['nome']}? (s/n): ").lower()
            if confirma == "s":
                professoras.pop(i)
                salvar(ARQ_PROFESSORAS, professoras)
                print(" Professora excluída!")
            else:
                print("Cancelado.")
            return
    
    print("Professora não encontrada.")

def login_professora():
    professoras = carregar(ARQ_PROFESSORAS)
    
    while True:
        print("   SISTEMA AEE - Educação Especial")
        print("1 - Entrar")
        print("2 - Cadastrar nova professora")
        print("3 - Excluir professora")
        print("0 - Sair do programa")
        
        op = input("\nOpção: ").strip()
        
        if op == "0":
            print("\n Até logo!")
            return None
        
        elif op == "2":
            cadastrar_professora(professoras)
        
        elif op == "3":
            excluir_professora(professoras)
        
        elif op == "1":
            if not professoras:
                print("\nNenhuma professora cadastrada. Cadastre-se primeiro.")
                continue
            
            print("\n--- Professoras ---")
            for p in professoras:
                print(f"{p['id']} - {p['nome']}")
            
            try:
                id_login = int(input("\nSeu ID: "))
            except ValueError:
                print("ID inválido.")
                continue
            
            prof = None
            for p in professoras:
                if p["id"] == id_login:
                    prof = p
                    break
            
            if not prof:
                print("Professora não encontrada.")
                continue
        
            if "senha" not in prof or prof["senha"] == "":
                print(f"\n{prof['nome']}, você ainda não tem senha.")
                nova_senha = input("Crie uma senha agora: ").strip()
                if not nova_senha:
                    print("Senha obrigatória.")
                    continue
                prof["senha"] = nova_senha
                salvar(ARQ_PROFESSORAS, professoras)
                print(" Senha criada!")
            
            senha_digitada = input("Digite sua senha: ").strip()
            if senha_digitada == prof["senha"]:
                print(f"\n Bem-vinda, {prof['nome']}!")
                return prof
            else:
                print(" Senha incorreta.")
        
        else:
            print("Opção inválida.")

def menu_principal(professora):
    criancas = carregar(ARQ_CRIANCAS)
    
    while True:
        print(f"\n{'='*40}")
        print(f"   Olá, {professora['nome']}!")
        print("="*40)
        print("1 - Listar crianças")
        print("2 - Cadastrar criança")
        print("3 - Selecionar criança (ver/editar)")
        print("4 - Excluir criança")
        print("5 - Trocar de usuário")
        print("0 - Sair do programa")
        
        op = input("\nOpção: ").strip()
        
        if op == "0":
            print("\n Até logo!")
            return "sair"
        
        elif op == "5":
            print("\n Trocando de usuário...")
            return "trocar"
        
        elif op == "1":
            listar(criancas)
        
        elif op == "2":
            cadastrar(criancas)
        
        elif op == "3":
            crianca = buscar_crianca(criancas)
            if crianca:
                menu_crianca(crianca, criancas)
        
        elif op == "4":
            excluir_crianca(criancas)
        
        else:
            print("Opção inválida.")

def main():
    print("  BEM-VINDO AO SISTEMA AEE")
    print("  Atendimento Educacional Especializado")
    
    while True:
        professora = login_professora()
        
        if not professora:
            break
        
        resultado = menu_principal(professora)
        
        if resultado == "sair":
            break

if __name__ == "__main__":
    main()