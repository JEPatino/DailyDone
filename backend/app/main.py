from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
from data.db import get_connection

app = FastAPI()

class TodoIn(BaseModel):
    title: str
   
@app.get("/todos")
def list_todos(conn=Depends(get_connection)):
    return conn.execute("SELECT * FROM todos ORDER by created_at").fetchall()


@app.post("/todos")
def create_todo(todo: TodoIn, conn=Depends(get_connection)):
    return conn.execute(
        "INSERT INTO todos (title) VALUES (%s) RETURNING *", (todo.title,)
    ).fetchone()

@app.patch("/todos/{todo_id}/toggle")
def toggle_todo(todo_id: int, conn=Depends(get_connection)):
    row = conn.execute(
        "UPDATE todos SET completed = NOT completed WHERE id = %s RETURNING *", (todo_id,)
    ).fetchone()
    if not row:
        raise HTTPException(404, "Todo not found")
    return row

@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int, conn=Depends(get_connection)):
    conn.execute("DELETE FROM todos WHERE id = %s", (todo_id,))
    return {"ok": True}