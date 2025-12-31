import sqlite3
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


# ---------- Pydantic Model ----------

class QuoteCreate(BaseModel):
    text: str
    author: str
    tags: str


# ---------- Database ----------

def get_db():
    conn = sqlite3.connect("quotes.db")
    conn.row_factory = sqlite3.Row
    return conn


# ---------- API ----------

@app.get("/")
def root():
    return {"message": "Quotes API is running"}


@app.get("/quotes")
def get_quotes():
    conn = get_db()
    cur = conn.cursor()
    rows = cur.execute("SELECT * FROM quotes").fetchall()
    conn.close()

    result = []
    for r in rows:
        result.append({
            "id": r["id"],
            "text": r["text"],
            "author": r["author"],
            "tags": r["tags"]
        })

    return result


@app.post("/quotes")
def add_quote(quote: QuoteCreate):
    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO quotes (text, author, tags) VALUES (?, ?, ?)",
        (quote.text, quote.author, quote.tags)
    )
    conn.commit()
    quote_id = cur.lastrowid
    conn.close()

    return {
        "id": quote_id,
        "text": quote.text,
        "author": quote.author,
        "tags": quote.tags
    }


@app.put("/quotes/{quote_id}")
def update_quote(quote_id, quote: QuoteCreate):
    conn = get_db()
    cur = conn.cursor()

    row = cur.execute(
        "SELECT * FROM quotes WHERE id = ?",
        (quote_id,)
    ).fetchone()

    if not row:
        conn.close()
        raise HTTPException(status_code=404, detail="Quote not found")

    cur.execute(
        "UPDATE quotes SET text = ?, author = ?, tags = ? WHERE id = ?",
        (quote.text, quote.author, quote.tags, quote_id)
    )
    conn.commit()
    conn.close()

    return {
        "id": quote_id,
        "text": quote.text,
        "author": quote.author,
        "tags": quote.tags
    }


@app.delete("/quotes/{quote_id}")
def delete_quote(quote_id):
    conn = get_db()
    cur = conn.cursor()

    row = cur.execute(
        "SELECT * FROM quotes WHERE id = ?",
        (quote_id,)
    ).fetchone()

    if not row:
        conn.close()
        raise HTTPException(status_code=404, detail="Quote not found")

    cur.execute(
        "DELETE FROM quotes WHERE id = ?",
        (quote_id,)
    )
    conn.commit()
    conn.close()

    return {"message": "Quote deleted successfully"}
