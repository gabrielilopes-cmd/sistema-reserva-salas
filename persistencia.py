import json
import os

PASTA = "data"


def carregar(ficheiro):
    caminho = os.path.join(PASTA, ficheiro)
    if not os.path.exists(caminho):
        return []
    with open(caminho, "r", encoding="utf-8") as f:
        return json.load(f)


def guardar(ficheiro, lista):
    os.makedirs(PASTA, exist_ok=True)
    with open(os.path.join(PASTA, ficheiro), "w", encoding="utf-8") as f:
        json.dump(lista, f, indent=2, ensure_ascii=False)


def novo_id(lista):
    return max([x["id"] for x in lista], default=0) + 1
