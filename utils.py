def ziskej_hodnost(nalezeno: int) -> str:

	if nalezeno >= 20:
		return "Nadporučík"

	elif nalezeno >= 18:
		return "Poručík"

	elif nalezeno >= 15:
		return "Podporučík"

	elif nalezeno >= 12:
		return "Rotmistr"

	elif nalezeno >= 9:
		return "Četař"

	elif nalezeno >= 6:
		return "Desátník"

	elif nalezeno >= 3:
		return "Svobodník"

	return "Vojín"


def postup_procenta(nalezeno: int, celkem: int = 20):

	return int((nalezeno / celkem) * 100)