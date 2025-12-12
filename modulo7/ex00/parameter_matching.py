#!/usr/bin/env python3

import sys

paramnum = len(sys.argv) -1
if paramnum != 0:

	param = (sys.argv[1])
	x = input("What was the parameter? ")
	if x == param:
		print("Good job!")
	elif x != param:
		print("Nope, sorry...")

else:
	print('none')

