from fastapi import FastAPI , Body

app = FastAPI() 


books = [
    {"id": 1, "title": "The Great Gatsby", "author": "F. Scott Fitzgerald"},
    {"id": 2, "title": "To Kill a Mockingbird", "author": "Harper Lee"},
    {"id": 3, "title": "1984", "author": "George Orwell"},  
    {"id": 4, "title": "Pride and Prejudice", "author": "Jane Austen"},
    {"id": 5, "title": "The Catcher in the Rye", "author": "J.D. Salinger"}
]


@app.get("/api-endpoint")
async def get_books():
    return books



# path parameter
@app.get("/api-endpoint/books/{book_id}")
async def get_book_by_id(book_id: int):
    for book in books:
        if book["id"] == book_id:
            return book
    return {"error": "Book not found"}

# query parameter
@app.get("/api-endpoint/search")
async def search_books(title: str):
    results = []
    for book in books:
        print(book.get("title").lower(), title.lower())
        if book.get("title").lower() == title.lower():
            results.append(book)
    return results

# path and query parameter
@app.get("/api-endpoint/books/{book_id}/search")
async def search_book_by_id_and_title(book_id: int, title: str):
    for book in books:
        if book["id"] == book_id and book["title"].lower() == title.lower():
            return book
    return {"error": "Book not found"}

# Post -- For creating a new resource or adding a new item to a collection. 
@app.post("/api-endpoint/books")
async def add_book( book =  Body() ):
    new_book = {
        "id": len(books) + 1,
        "title": book.get("title"),
        "author": book.get("author")
    }
    books.append(new_book)
    return new_book

# put -- For updating an existing resource or replacing it entirely.
@app.put("/api-endpoint/books/{book_id}")
async def update_book(book_id: int, updated_book = Body()):
    for book in books:
        if book["id"] == book_id:
            book["title"] = updated_book.get("title", book["title"])
            book["author"] = updated_book.get("author", book["author"])
            return book
    return {"error": "Book not found"}

# delete -- For removing a resource from the server.
@app.delete("/api-endpoint/books/{book_id}")
async def delete_book(book_id: int):
    for book in books:
        if book["id"] == book_id:
            books.remove(book)
            return {"message": "Book deleted successfully"}
    return {"error": "Book not found"}