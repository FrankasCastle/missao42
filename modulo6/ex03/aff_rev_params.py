#!/usr/bin/env python3

import sys

param = (sys.argv[1:])
reversed_param = param[::-1]

if len(param) >= 2 :
	for final in reversed_param:
		print (final)

else: 
	print("none")

