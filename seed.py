from database import SessionLocal
from models import Session

db = SessionLocal()

if db.query(Session).count() == 0:

	vyprava = Session(
		kod="1866",
		nazev="Střet u Žernova",
		aktivni=True
	)

	db.add(vyprava)
	db.commit()

	print("Výprava vytvořena.")
else:
	print("Výprava již existuje.")

from models import Achievement

achievementy = [

	("První stopa","Najdi první dokument","uspJedna.png"),

	("Kurýr","Najdi první dopis","kuryr.png"),

	("Kartograf","Najdi první mapu","kartograf.png"),

	("Fotograf","Najdi první fotografii","fotograf.png"),

	("Archivář","Najdi první zápisník","archivar.png"),

	("Pozorný badatel","Najdi 5 dokumentů","badatel1.png"),

	("Badatel","Najdi 10 dokumentů","badatel2.png"),

	("Zkušený badatel","Najdi 15 dokumentů","badatel3.png"),

	("Historik","Najdi všech 20 dokumentů","historik.png"),

	("Mapový expert","Najdi všechny mapy","mapy.png"),

	("Mistr korespondence","Najdi všechny dopisy","dopisy.png"),

	("Očitý svědek","Najdi všechny fotografie","foto.png"),

	("Sběratel zápisků","Najdi všechny zápisky","zapisnik.png"),

	("Znalec bojiště","Najdi všechny typy dokumentů","znalec.png"),

	("Strážce historie","Získej všechny odznaky","master.png")

]

for nazev,popis,ikona in achievementy:

	db.add(

		Achievement(

			nazev=nazev,

			popis=popis,

			ikona=ikona

		)

	)

db.commit()

from models import Zaznam

zaznamy = [

	Zaznam(
		kod="ZS001",
		nazev="Dopis domů",
		typ="dopis",
		datum="26. června 1866",
		text="""Milovaná Marie,

		Dorazili jsme do okolí České Skalice.
		Nikdo z nás netuší, co přinesou další dny.

		Tvůj Jan."""
	),

	Zaznam(
		kod="ZS002",
		nazev="Fotografie kostela",
		typ="fotografie",
		datum="27. června 1866",
		text="Na fotografii je zachycen kostel v České Skalici."
	),

	Zaznam(
		kod="ZS003",
		nazev="Mapa bojiště",
		typ="mapa",
		datum="27. června 1866",
		text="Mapa zachycuje rozmístění rakouských a pruských vojsk."
	)

]

for zaznam in zaznamy:
	db.add(zaznam)

db.commit()

db.close()