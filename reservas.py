from datetime import datetime

import persistencia

FICHEIRO = "reservas.json"


def listar():
    return persistencia.carregar(FICHEIRO)


def validar(id_espaco, data, inicio, fim, ignorar_id=None):
    """Verifica as regras. Dá erro (ValueError) se alguma falhar."""
    try:
        ini = datetime.strptime(data + " " + inicio, "%Y-%m-%d %H:%M")
        fi = datetime.strptime(data + " " + fim, "%Y-%m-%d %H:%M")
    except ValueError:
        raise ValueError("Data ou hora inválida (use AAAA-MM-DD e HH:MM).")

    if ini < datetime.now():
        raise ValueError("Não se pode reservar no passado.")
    minutos = (fi - ini).total_seconds() / 60
    if minutos < 30 or minutos > 720:
        raise ValueError("A duração tem de ser entre 30 minutos e 12 horas.")

    # Conflito: mesma sala, mesmo dia e horários que se cruzam
    for r in listar():
        if r["id"] != ignorar_id and r["id_espaco"] == id_espaco and r["data"] == data:
            if inicio < r["fim"] and fim > r["inicio"]:
                raise ValueError("A sala já está reservada nesse horário.")


def criar(id_utilizador, id_espaco, data, inicio, fim):
    validar(id_espaco, data, inicio, fim)
    lista = listar()
    nova = {
        "id": persistencia.novo_id(lista),
        "id_utilizador": id_utilizador,
        "id_espaco": id_espaco,
        "data": data,
        "inicio": inicio,
        "fim": fim,
    }
    lista.append(nova)
    persistencia.guardar(FICHEIRO, lista)


def atualizar(id, data, inicio, fim):
    lista = listar()
    for r in lista:
        if r["id"] == id:
            validar(r["id_espaco"], data, inicio, fim, ignorar_id=id)
            r["data"] = data
            r["inicio"] = inicio
            r["fim"] = fim
            persistencia.guardar(FICHEIRO, lista)
            return
    raise ValueError("Reserva não encontrada.")


def cancelar(id):
    lista = listar()
    nova = [r for r in lista if r["id"] != id]
    if len(nova) == len(lista):
        raise ValueError("Reserva não encontrada.")
    persistencia.guardar(FICHEIRO, nova)
