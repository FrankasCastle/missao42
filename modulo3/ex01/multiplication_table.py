num =  int(input("Enter a number "))
base = 0
while base <= 9:
	total = num * base
	print(f"{base} x {num} = {total}")
	base = base + 1
