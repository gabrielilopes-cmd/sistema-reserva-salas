import persistencia

FICHEIRO = "espacos.json"


def listar():
    return persistencia.carregar(FICHEIRO)


def criar(nome, capacidade):
    if nome == "" or capacidade <= 0:
        raise ValueError("Nome vazio ou capacidade inválida.")
    lista = listar()
    novo = {"id": persistencia.novo_id(lista), "nome": nome, "capacidade": capacidade}
    lista.append(novo)
    persistencia.guardar(FICHEIRO, lista)


def atualizar(id, nome, capacidade):
    if nome == "" or capacidade <= 0:
        raise ValueError("Nome vazio ou capacidade inválida.")
    lista = listar()
    for e in lista:
        if e["id"] == id:
            e["nome"] = nome
            e["capacidade"] = capacidade
            persistencia.guardar(FICHEIRO, lista)
            return
    raise ValueError("Espaço não encontrado.")


def remover(id):
    lista = listar()
    nova = [e for e in lista if e["id"] != id]
    if len(nova) == len(lista):
        raise ValueError("Espaço não encontrado.")
    persistencia.guardar(FICHEIRO, nova)
