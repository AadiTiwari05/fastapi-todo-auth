from fastapi import FastAPI
from .database import engine, Base
from .routes import user, todo

Base.metadata.create_all(bind=engine)

app = FastAPI(title="ToDo API with Auth")

app.include_router(user.router)
app.include_router(todo.router)
