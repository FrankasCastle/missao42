#!/usr/bin/env python3

import sys

if len(sys.argv) != 3:
	print('none')

else:
	num1 = int(sys.argv[1])
	num2 = int(sys.argv[2])

	if num1 > num2:
		print('none')

	else:
		lista = []
		contagem = num2 - num1
		for diff in range(contagem + 1):
			lista.append(num1 + diff)
		print(lista)

