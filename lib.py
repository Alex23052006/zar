import random

def dice() -> int:
	return random.randint(1, 6)

def statement(a: int, b: int) -> str:
	if a + b == 12:
		return "Dau cu zarul 6 6 ca mine nu se mai naste"
	elif a + b == 11:
		return "Dau cu zarul %d %d n-am nevoie de servici", max(a, b), min(a, b)
	else:
		return "Dau cu zarul %d %d", a, b
