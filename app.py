
from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse ,RedirectResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/", response_class=HTMLResponse)
def home():
    with open("index.html", "r") as file:
        return file.read()



@app.get("/register.html", response_class=HTMLResponse)
def ragister_page():
    with open("ragister.html", "r") as file:
        return file.read()

@app.get("/login.html", response_class=HTMLResponse)
def login_page():
    with open("login.html", "r") as file:
        return file.read()


@app.get("/multi.html", response_class=HTMLResponse)
def multimedia_page():
    with open("multi.html", "r") as file:
        return file.read()


@app.post("/register.html")
def register(
    name: str = Form(...),
    email: str = Form(...),
    password: str = Form(...),
    gender: str = Form(...)
):
    with open("users.txt", "a") as file:
        file.write(f"{name},{email},{password},{gender}\n")

    return RedirectResponse("/multi.html", status_code=303)


@app.post("/login.html")
def login(
    email: str = Form(...),
    password: str = Form(...)
):
    with open("users.txt", "r") as file:
        for line in file:
            data = line.strip().split(",")

            if len(data) == 4 and data[1] == email and data[2] == password:
                return RedirectResponse("/multi.html", status_code=303)

    return RedirectResponse("/login.html?error=1", status_code=303)