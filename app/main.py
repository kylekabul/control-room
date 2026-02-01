from fastapi import FastAPI

from app.api.routes import auth, tasks, calendar, chat, brain

app = FastAPI()

app.include_router(auth.router)
app.include_router(tasks.router)
app.include_router(calendar.router)
app.include_router(chat.router)
app.include_router(brain.router)


@app.get("/")
def root():
    return {"status": "online"}
