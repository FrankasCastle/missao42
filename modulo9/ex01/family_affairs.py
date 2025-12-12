#!/usr/bin/env python3

familia = {
    "florian": "red",
    "marie": "blond",
    "virginie": "brunette",
    "david": "red",
    "franck": "red"
}

def find_the_redheads(familia):

    def is_red(nome):
        if familia[nome] == "red":
            return True
        else:
            return False

    result = filter(is_red, familia.keys())
    result = list(result)

    return result

print(find_the_redheads(familia))
