#!/usr/bin/env python3
import sys
param = " " .join(sys.argv[1:])
lower_param = param.lower()
if param:
        print(lower_param)
else:
        print("none")

