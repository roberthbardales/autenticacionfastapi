from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

app = FastAPI()

templates = Jinja2Templates(directory="templates")


@app.get("/hola", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(
        request,
        "index.html",
        {"mensaje": "Hola desde FastAPI 👋"}
    )


productos=[]

@app.get("/productos")
def listar_productos():
    return {"productos":productos}


@app.post("/productos")
def agregar(nombre:str):
    productos.append(nombre)
    return {"mensaje":"producto agregado","producto":nombre}






