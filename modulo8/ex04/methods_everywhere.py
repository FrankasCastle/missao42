#!/usr/bin/env python3

import sys

def shrink(entrada):
	return entrada[:8]

def enlarge(entrada):
	return entrada + ('Z' * (8 - len(entrada)))

param = (sys.argv[1:])

if len(param) == 8:
	print('none')

for i in param:
	if len(i) > 8:
		print(shrink(i))

	elif len(i) < 8:
		print(enlarge(i))

	else:
		print(i)
