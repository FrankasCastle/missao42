#!/usr/bin/env python3

import sys

if len(sys.argv) != 2:
	print('none')
else:
	param = (sys.argv[1])
	cont = 0

	for letra in param:
		if letra == 'z':
			cont = cont + 1

	if cont == 0:
		print('none')

	else:
		print('z' * cont)


