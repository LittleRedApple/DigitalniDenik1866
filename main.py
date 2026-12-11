from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from routes.login import router as login_router
from routes.denik import router as denik_router
from routes.profil import router as profil_router
from routes.zaznamy import router as zaznamy_router
from routes.zaznam import router as zaznam_router
from routes.qr import router as qr_router

app = FastAPI(
	title="Digitální deník badatele"
)

app.mount(
	"/static",
	StaticFiles(directory="static"),
	name="static"
)

app.include_router(login_router)
app.include_router(denik_router)
app.include_router(profil_router)
app.include_router(zaznamy_router)
app.include_router(zaznam_router)
app.include_router(qr_router)
