from fastapi import FastAPI, HTTPException

app = FastAPI()

BOOKS = {
    "978-0141439518": {"title": "Pride and Prejudice", "stock": 4},
    "978-0451524935": {"title": "1984", "stock": 0},
}

@app.get("/books/{isbn}")
def get_book(isbn: str):
    book = BOOKS.get(isbn)
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return {"isbn": isbn, **book, "in_stock": book["stock"] > 0}