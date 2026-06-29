from fastapi import FastAPI

app = FastAPI()

books = [
    {"id": 1, "title": "Python Basic", "author": "Nguyen Van A", "category": "programming", "year": 2022, "is_available": True},
    {"id": 2, "title": "Web API Design", "author": "Tran Van B", "category": "web", "year": 2021, "is_available": False},
    {"id": 6, "title": "FastAPI Basic", "author": "Nguyen Van A", "category": "web", "year": 2023, "is_available": True}
]

@app.get("/books/statistics")
def get_statistics():
    total = len(books)
    available = sum(1 for b in books if b["is_available"])
    return {"total_books": total, "available_books": available, "borrowed_books": total - available}

@app.get("/books/categories")
def get_categories():
    return {"categories": list({b["category"] for b in books})}

@app.get("/books/latest")
def get_latest_book():
    return max(books, key=lambda b: b["year"]) if books else {"message": "No books available"}