# Módulo 1 - Utilizadores 
import persistencia

FICHEIRO = "utilizadores.json"


def listar():
    return persistencia.carregar(FICHEIRO)


def criar(nome, email):
    if nome == "" or "@" not in email:
        raise ValueError("Nome vazio ou email inválido.")
    lista = listar()
    novo = {"id": persistencia.novo_id(lista), "nome": nome, "email": email}
    lista.append(novo)
    persistencia.guardar(FICHEIRO, lista)


def atualizar(id, nome, email):
    if nome == "" or "@" not in email:
        raise ValueError("Nome vazio ou email inválido.")
    lista = listar()
    for u in lista:
        if u["id"] == id:
            u["nome"] = nome
            u["email"] = email
            persistencia.guardar(FICHEIRO, lista)
            return
    raise ValueError("Utilizador não encontrado.")


def remover(id):
    lista = listar()
    nova = [u for u in lista if u["id"] != id]
    if len(nova) == len(lista):
        raise ValueError("Utilizador não encontrado.")
    persistencia.guardar(FICHEIRO, nova)
