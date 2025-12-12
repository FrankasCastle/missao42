#!/usr/bin/env python3

pessoas = {
    "jean": "valjean",
    "grace": "hopper",
    "xavier": "niel",
    "fifi": "brindacier",
}

def array_de_nomes(dict):
    lista = []
    for nome, sobrenome in dict.items():
        lista.append(nome.capitalize() + " " + sobrenome.capitalize())
    return lista

print(array_de_nomes(pessoas))
