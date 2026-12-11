from fastapi import APIRouter, Depends, Form, Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from database import get_db
from models import Session as GameSession
from models import Uzivatel

router = APIRouter()

templates = Jinja2Templates(directory="templates")


@router.get("/")
def login_page(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="login.html",
        context={
            "chyba": None
        }
    )


@router.post("/login")
def login(
    request: Request,
    jmeno: str = Form(...),
    kod: str = Form(...),
    db: Session = Depends(get_db)
):

    session = db.query(GameSession).filter(
        GameSession.kod == kod.upper(),
        GameSession.aktivni == True
    ).first()

    if session is None:

        return templates.TemplateResponse(
            request=request,
            name="login.html",
            context={
                "chyba": "Neplatný kód výpravy."
            }
        )

    uzivatel = Uzivatel(
        jmeno=jmeno,
        session_id=session.id
    )

    db.add(uzivatel)
    db.commit()
    db.refresh(uzivatel)

    response = RedirectResponse(
        url="/denik",
        status_code=303
    )

    response.set_cookie(
        key="uzivatel_id",
        value=str(uzivatel.id),
        httponly=True
    )

    return response