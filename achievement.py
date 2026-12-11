from models import Achievement
from models import UzivatelAchievement
from models import UzivatelZaznam
from models import Zaznam


def odemkni(db, uzivatel_id, achievement_id):

	existuje = db.query(UzivatelAchievement).filter(
		UzivatelAchievement.uzivatel_id == uzivatel_id,
		UzivatelAchievement.achievement_id == achievement_id
	).first()

	if existuje is None:

		db.add(
			UzivatelAchievement(
				uzivatel_id=uzivatel_id,
				achievement_id=achievement_id
			)
		)


def zkontroluj_achievementy(db, uzivatel):

	zaznamy = db.query(UzivatelZaznam).filter(
		UzivatelZaznam.uzivatel_id == uzivatel.id
	).all()

	pocet = len(zaznamy)

	# Achievementy za počet

	if pocet >= 1:
		odemkni(db, uzivatel.id, 1)

	if pocet >= 5:
		odemkni(db, uzivatel.id, 6)

	if pocet >= 10:
		odemkni(db, uzivatel.id, 7)

	if pocet >= 15:
		odemkni(db, uzivatel.id, 8)

	if pocet >= 20:
		odemkni(db, uzivatel.id, 9)

	typy = []

	for nalezeny in zaznamy:

		zaznam = db.query(Zaznam).filter(
			Zaznam.id == nalezeny.zaznam_id
		).first()

		if zaznam:
			typy.append(zaznam.typ)

	if "dopis" in typy:
		odemkni(db, uzivatel.id, 2)

	if "mapa" in typy:
		odemkni(db, uzivatel.id, 3)

	if "fotografie" in typy:
		odemkni(db, uzivatel.id, 4)

	if "zapisnik" in typy:
		odemkni(db, uzivatel.id, 5)

	db.commit()