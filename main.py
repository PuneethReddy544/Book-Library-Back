from fastapi import FastAPI
from pydantic import BaseModel
# from fastapi.middleware.cors import CORSMiddleware
app = FastAPI()

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )


# Temporary database
books = [
    {
        "id": 1,
        "title": "Python Basics",
        "author": "Puneeth"
    },
    {
        "id": 2,
        "title": "FastAPI Guide",
        "author": "John"
    }
]

@app.get("/")
def home():
    return {"message": "Mini Library API"}

@app.get("/books")
def get_books():
    return books

@app.get("/books/{id}")
def get_book(id: int):

    for book in books:
        if book["id"] == id:
            return book

    return {"error": "Book not found"}

class Book(BaseModel):
    id: int
    title: str
    author: str
    
@app.post("/books")
def create_book(book: Book):

    books.append(book.dict())

    return {
        "message": "Book added successfully",
        "book": book
    }

@app.put("/books/{id}")
def update_book(id: int, updated_book: Book):

    for index, book in enumerate(books):

        if book["id"] == id:

            books[index] = updated_book.dict()

            return {
                "message": "Book updated successfully"
            }

    return {"error": "Book not found"}    

@app.delete("/books/{id}")
def delete_book(id: int):

    for index, book in enumerate(books):

        if book["id"] == id:

            books.pop(index)

            return {
                "message": "Book deleted successfully"
            }

    return {"error": "Book not found"}