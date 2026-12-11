from sqlalchemy import (
	Column,
	Integer,
	String,
	Boolean,
	ForeignKey
)

from sqlalchemy.orm import relationship
from database import Base


class Session(Base):

	__tablename__ = "sessions"
	id = Column(Integer, primary_key=True)
	kod = Column(String, unique=True)
	nazev = Column(String)
	aktivni = Column(Boolean)
	uzivatele = relationship(
		"Uzivatel",
		back_populates="session"
	)


class Uzivatel(Base):

	__tablename__ = "uzivatele"
	id = Column(Integer, primary_key=True)
	jmeno = Column(String)
	nalezeno = Column(Integer, default=0)
	session_id = Column(
		Integer,
		ForeignKey("sessions.id")
	)

	session = relationship(
		"Session",
		back_populates="uzivatele"
	)


class Achievement(Base):

	__tablename__ = "achievementy"
	id = Column(Integer, primary_key=True)
	nazev = Column(String)
	popis = Column(String)
	ikona = Column(String)
	uzivatele = relationship(
		"UzivatelAchievement",
		back_populates="achievement"
	)


class UzivatelAchievement(Base):

	__tablename__ = "uzivatel_achievement"

	uzivatel_id = Column(
		Integer,
		ForeignKey("uzivatele.id"),
		primary_key=True
	)

	achievement_id = Column(
		Integer,
		ForeignKey("achievementy.id"),
		primary_key=True
	)
	uzivatel = relationship("Uzivatel")
	achievement = relationship(
		"Achievement",
		back_populates="uzivatele"
	)


class Zaznam(Base):
	__tablename__ = "zaznamy"
	id = Column(Integer, primary_key=True)
	kod = Column(String, unique=True)
	nazev = Column(String, nullable=False)
	typ = Column(String, nullable=False)
	datum = Column(String)
	text = Column(String)
	obrazek = Column(String, nullable=True)

class UzivatelZaznam(Base):

	__tablename__ = "uzivatel_zaznam"

	uzivatel_id = Column(
		Integer,
		ForeignKey("uzivatele.id"),
		primary_key=True
	)

	zaznam_id = Column(
		Integer,
		ForeignKey("zaznamy.id"),
		primary_key=True
	)

	datum_nalezeni = Column(String)
	zaznam = relationship("Zaznam")