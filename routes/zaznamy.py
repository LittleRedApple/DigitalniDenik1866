from fastapi import APIRouter, Depends, Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from database import get_db
from models import Uzivatel
from models import Zaznam

router = APIRouter()

templates = Jinja2Templates(directory="templates")


@router.get("/zaznamy")
def zaznamy(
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

    from models import UzivatelZaznam

    nalezene = db.query(UzivatelZaznam).filter(UzivatelZaznam.uzivatel_id == uzivatel.id).all()

    return templates.TemplateResponse(
        request=request,
        name="zaznamy.html",
        context={
            "uzivatel": uzivatel,
            "zaznamy": nalezene
        }
    )