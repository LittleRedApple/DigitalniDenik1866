from fastapi import APIRouter, Depends, Form, Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from database import get_db
from models import Uzivatel
from models import Zaznam
from models import UzivatelZaznam
from achievement import zkontroluj_achievementy

router = APIRouter()

templates = Jinja2Templates(directory="templates")


@router.get("/qr")
def qr(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="qrTEST.html"
    )


@router.post("/odemknout")
def odemknout(
    request: Request,
    kod: str = Form(...),
    db: Session = Depends(get_db)
):

    kod = kod.strip().upper()

    uzivatel_id = request.cookies.get("uzivatel_id")

    if uzivatel_id is None:
        return RedirectResponse("/", status_code=303)

    uzivatel = db.query(Uzivatel).filter(
        Uzivatel.id == int(uzivatel_id)
    ).first()

    if uzivatel is None:
        return RedirectResponse("/", status_code=303)

    zaznam = db.query(Zaznam).filter(
        Zaznam.kod == kod
    ).first()

    if zaznam is None:
        return RedirectResponse("/zaznamy", status_code=303)

    existuje = db.query(UzivatelZaznam).filter(
        UzivatelZaznam.uzivatel_id == uzivatel.id,
        UzivatelZaznam.zaznam_id == zaznam.id
    ).first()

    if existuje is None:

        db.add(
            UzivatelZaznam(
                uzivatel_id=uzivatel.id,
                zaznam_id=zaznam.id,
                datum_nalezeni="Dnes"
            )
        )

        uzivatel.nalezeno += 1

        db.commit()

        zkontroluj_achievementy(
            db,
            uzivatel
        )

    return RedirectResponse(
        f"/zaznam/{zaznam.id}",
        status_code=303
    )