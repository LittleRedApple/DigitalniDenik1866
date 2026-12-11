from fastapi import APIRouter, Depends, Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from database import get_db
from models import Zaznam
from models import UzivatelZaznam

router = APIRouter()

templates = Jinja2Templates(directory="templates")


@router.get("/zaznam/{id}")
def zaznam(
    id: int,
    request: Request,
    db: Session = Depends(get_db)
):

    uzivatel = request.cookies.get("uzivatel_id")

    if uzivatel is None:
        return RedirectResponse("/", status_code=303)

    uzivatel_zaznam = db.query(UzivatelZaznam).filter(
        UzivatelZaznam.uzivatel_id == int(uzivatel),
        UzivatelZaznam.zaznam_id == id
    ).first()

    if uzivatel_zaznam is None:
        return RedirectResponse("/zaznamy", status_code=303)

    zaznam = db.query(Zaznam).filter(
        Zaznam.id == id
    ).first()

    if zaznam is None:
        return RedirectResponse("/zaznamy", status_code=303)

    return templates.TemplateResponse(
        request=request,
        name="zaznam.html",
        context={
            "zaznam": zaznam
        }
    )