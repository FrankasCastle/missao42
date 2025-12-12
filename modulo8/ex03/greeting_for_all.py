#!/usr/bin/env python3

def greetings(entrada=0):
	tipo = isinstance(entrada, str)

	if entrada == 0:
		print("Hello, noble stranger")

	elif type(entrada) != str:
		print("Error! It was not a name.")

	else:
		print(f"Hello, {entrada}")

greetings('Alexandra')


