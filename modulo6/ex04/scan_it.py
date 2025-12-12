#!/usr/bin/env python3 

import sys

param1 = (sys.argv[1])
param2 = (sys.argv[2])
contador = param2.count(param1)

if contador < 2:
	print("none")

else:
	print(contador)

