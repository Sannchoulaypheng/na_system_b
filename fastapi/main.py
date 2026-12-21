from contextlib import asynccontextmanager
import asyncpg
from fastapi import FastAPI, HTTPException
from db import (
    create_table,
    create_user,
    read_user,
    update_user,
    delete_user,
    sign_in,
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_table()
    yield


app = FastAPI(lifespan=lifespan)


@app.post("/create_user")
async def create_user_endpoint(username: str, password: str):
    try:
        await create_user(username, password)
    except asyncpg.UniqueViolationError:
        raise HTTPException(status_code=409, detail="Username already exists")
    return "created"


@app.post("/read_user")
async def read_user_endpoint():
    return await read_user()


@app.post("/sign_in")
async def sign_in_endpoint(username: str, password: str):
    user = await sign_in(username, password)
    if user is None:
        raise HTTPException(status_code=401, detail="Invalid username or password")
    return user


@app.post("/update_user")
async def update_user_endpoint(id: int, username: str, password: str):
    await update_user(id, username, password)
    return "updated"


@app.post("/delete_user")
async def delete_user_endpoint(id: int):
    await delete_user(id)
    return "deleted"
