from fastapi import APIRouter, Depends, Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from database import get_db
from models import Uzivatel

router = APIRouter()

templates = Jinja2Templates(directory="templates")


@router.get("/denik")
def denik(
    request: Request,
    db: Session = Depends(get_db)
):

    uzivatel_id = request.cookies.get("uzivatel_id")

    if uzivatel_id is None:
        return RedirectResponse("/")

    uzivatel = db.query(Uzivatel).filter(
        Uzivatel.id == int(uzivatel_id)
    ).first()

    if uzivatel is None:
        return RedirectResponse("/")

    return templates.TemplateResponse(
        request=request,
        name="denik.html",
        context={
            "uzivatel": uzivatel
        }
    )