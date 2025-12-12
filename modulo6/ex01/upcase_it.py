#!/usr/bin/env python3
import sys
param = " " .join(sys.argv[1:])
upper_param = param.upper()
if param:
        print(upper_param)
else:
	print("none")
