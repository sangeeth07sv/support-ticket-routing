from fastapi import FastAPI
from fastapi.responses import RedirectResponse

from backend import router as api
from frontend import router as pages

app = FastAPI()
app.include_router(api)
app.include_router(pages)


@app.get("/", include_in_schema=False)
def home():
    return RedirectResponse("/ticket-routing")
