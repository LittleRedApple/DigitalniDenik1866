from fastapi import APIRouter, Depends, Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from database import get_db
from models import (
    Uzivatel,
    Achievement,
    UzivatelAchievement
)

router = APIRouter()

templates = Jinja2Templates(directory="templates")


@router.get("/profil")
def profil(
    request: Request,
    db: Session = Depends(get_db)
):

    uzivatel_id = request.cookies.get("uzivatel_id")

    if uzivatel_id is None:
        return RedirectResponse("/", status_code=303)

    uzivatel = db.query(Uzivatel).filter(
        Uzivatel.id == int(uzivatel_id)
    ).first()

    if uzivatel is None:
        return RedirectResponse("/", status_code=303)

    if uzivatel.nalezeno >= 20:
        hodnost = "Generál"
    elif uzivatel.nalezeno >= 15:
        hodnost = "Plukovník"
    elif uzivatel.nalezeno >= 10:
        hodnost = "Major"
    elif uzivatel.nalezeno >= 5:
        hodnost = "Kapitán"
    elif uzivatel.nalezeno >= 3:
        hodnost = "Desátník"
    else:
        hodnost = "Vojín"

    procenta = (uzivatel.nalezeno / 20) * 100

    achievementy = db.query(Achievement).all()

    odemcene = db.query(UzivatelAchievement).filter(
        UzivatelAchievement.uzivatel_id == uzivatel.id
    ).all()

    odemcene_id = [
        a.achievement_id
        for a in odemcene
    ]

    return templates.TemplateResponse(
        request=request,
        name="profil.html",
        context={
            "uzivatel": uzivatel,
            "hodnost": hodnost,
            "procenta": procenta,
            "achievementy": achievementy,
            "odemcene": odemcene_id
        }
    )