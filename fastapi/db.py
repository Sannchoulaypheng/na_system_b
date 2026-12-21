import asyncio
import os
import asyncpg

DB_HOST = os.getenv("POSTGRES_HOST", "postgresql")
DB_PORT = int(os.getenv("POSTGRES_PORT", "5432"))
DB_USER = os.getenv("POSTGRES_USER", "admin")
DB_PASSWORD = os.getenv("POSTGRES_PASSWORD", "adminadmin")
DB_NAME = os.getenv("POSTGRES_DB", "database")


async def get_connection() -> asyncpg.Connection:
    return await asyncpg.connect(
        host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME,
    )


async def create_table():
    conn = await get_connection()
    try:
        await conn.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id SERIAL PRIMARY KEY,
                username TEXT UNIQUE,
                password TEXT
            )
            """
        )
    finally:
        await conn.close()


async def create_user(username: str, password: str):
    conn = await get_connection()
    try:
        await conn.execute(
            "INSERT INTO users (username, password) VALUES ($1, $2)",
            username,
            password,
        )
    finally:
        await conn.close()


async def read_user():
    conn = await get_connection()
    try:
        rows = await conn.fetch("SELECT id, username, password FROM users ORDER BY id")
        return [dict(row) for row in rows]
    finally:
        await conn.close()


async def update_user(id: int, username: str, password: str):
    conn = await get_connection()
    try:
        await conn.execute(
            "UPDATE users SET username = $1, password = $2 WHERE id = $3",
            username,
            password,
            id,
        )
    finally:
        await conn.close()


async def delete_user(id: int):
    conn = await get_connection()
    try:
        await conn.execute("DELETE FROM users WHERE id = $1", id)
    finally:
        await conn.close()


async def sign_in(username: str, password: str):
    conn = await get_connection()
    try:
        row = await conn.fetchrow(
            "SELECT * FROM users WHERE username = $1 AND password = $2",
            username,
            password,
        )
        return dict(row) if row else None
    finally:
        await conn.close()


if __name__ == "__main__":
    # asyncio.run(create_table())
    # asyncio.run(create_user("alice", "secret123"))
    # print(asyncio.run(read_user()))
    # print(asyncio.run(sign_in("alice", "secret123")))
    # asyncio.run(update_user(1, "alice_updated", "newpass456"))
    # asyncio.run(delete_user(1))
    pass
