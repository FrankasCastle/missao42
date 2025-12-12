#!/usr/bin/env python3
import sys

texto = (sys.argv[1:])

if len(sys.argv) < 2:
	print('none')

def downcase_it(text):
	return text.lower()


if len(sys.argv) < 1:
	print('none')

else:
	for text in texto:
		print(downcase_it(text))
