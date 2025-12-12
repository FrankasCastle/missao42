#!/usr/bin/env python3

import sys

param = (sys.argv[1:])

print(f"parameters: {len(param)}")

for nomes in param:
	print(f"{nomes}: {len(nomes)}")
