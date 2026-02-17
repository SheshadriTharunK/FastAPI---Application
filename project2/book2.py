from fastapi import FastAPI, Body , Path, Query, HTTPException # importing the FastAPI class from the fastapi module to create an instance of the application.
from pydantic import BaseModel, Field   # importing the BaseModel class from the pydantic module, which is used for data validation and serialization.
from typing import List, Optional  # importing List and Optional from the typing module to specify types for function parameters and return values.
from starlette import status  # importing the status module from starlette to use HTTP status codes in responses.

app = FastAPI() # creating an instance of the FastAPI class, which will be used to define routes and handle requests.


# creating a list of books, where each book is represented as an instance of the Book class. Each book has attributes such as id, title, author, description, and rating. This list serves as a simple in-memory database for the application.
class Book:
     id : int 
     title : str 
     author : str 
     description : str
     rating : float

     def __init__(self, id, title, author, description, rating): 
          self.id = id 
          self. title = title
          self.author = author
          self.description = description
          self.rating = rating

class BookModel(BaseModel):
        id : Optional[int] = Field(description="The unique identifier for the book. This field is optional and will be automatically assigned when a new book is added.", default=None)
        title : str = Field(min_length=3, max_length=100)
        author : str = Field(min_length=3, max_length=50)
        description : str = Field(min_length=10, max_length=500)
        rating : float = Field(ge=0, le=5)

        model_config = {
            "json_schema_extra": {
                "example": {
                    "title": "The Great Gatsby",
                    "author": "F. Scott Fitzgerald",
                    "description": "A novel set in the Roaring Twenties that explores themes of wealth, love, and the American Dream.",
                    "rating": 4.5
                }
            } 
        }

books = [
    Book(1, "The Great Gatsby", "F. Scott Fitzgerald", "A novel set in the Roaring Twenties that explores themes of wealth, love, and the American Dream.", 4.5),
    Book(2, "To Kill a Mockingbird", "Harper Lee", "A novel that addresses racial injustice and moral growth in the Deep South through the  eyes of a young", 4.8),
    Book(3, "1984", "George Orwell", "A dystopian novel that explores themes of totalitarianism, surveillance, and individuality in a society under constant watch.", 4.7),
    Book(4, "Pride and Prejudice", "Jane Austen", "A classic novel that delves into themes of love, class, and societal expectations through the story of Elizabeth Bennet and Mr. Darcy.", 4.6),
    Book(5, "The Catcher in the Rye", "J.D. Salinger", "A coming-of-age novel that follows the experiences of Holden Caulfield as he navigates adolescence and grapples with themes of identity and alienation.", 4.3)
]


@app.get("/books/get_books", status_code = status.HTTP_200_OK)
async def root():
    return books 


@app.get("/books/get_book/{book_id}")
async def get_book(book_id: int = Path (gt =0), status_code = status.HTTP_200_OK  ):
     for book in books:
          if book.id == book_id:
               return book
     raise HTTPException(status_code=404, detail=f"Book with id {book_id} not found.")

@app.get("/books/get_book_by_rating", status_code = status.HTTP_200_OK)
async def get_book_by_rating(book_rating: float = Query(ge=0, le=5)):
     books_to_return = []
     for book in books:
          if book.rating == book_rating:
                books_to_return.append(book)
     return books_to_return

@app.post("/books/add_book", status_code = status.HTTP_201_CREATED)
async def add_book(book : BookModel):
    new_book = Book(**BookModel.model_dump(book))
    print(new_book.id, new_book.title, new_book.author, new_book.description, new_book.rating)
    new_book.id = find_book_id(new_book)
    books.append(new_book)
    return book


@app.put("/books/update_book/{book_id}", status_code = status.HTTP_200_OK)
async def update_book(book_id: int, book: BookModel):
        book_changed = False
        for b in books:
            if b.id == book_id:
                b.title = book.title
                b.author = book.author
                b.description = book.description
                b.rating = book.rating
                book_changed = True
                return b
        if not book_changed:
            raise HTTPException(status_code=404, detail=f"Book with id {book_id} not found.")
                
@app.delete("/books/delete_book/{book_id}", status_code = status.HTTP_204_NO_CONTENT)
async def delete_book(book_id: int = Path(gt=0)):
        book_changed = False
        for b in books:
            if b.id == book_id:
                books.remove(b)
                book_changed = True
        if not book_changed:
            raise HTTPException(status_code=404, detail=f"Book with id {book_id} not found.")


def find_book_id(book: Book):
     if len(books) > 0: 
        book_id = books[-1].id + 1
     else:
        book_id = 1
     return book_id 


@app.patch("/books/update_book_rating/{book_id}", status_code = status.HTTP_200_OK)
async def update_book_rating(book_id: int, book_rating: float = Query(ge=0, le=5)):
        book_changed = False
        for b in books:
            if b.id == book_id:
                b.rating = book_rating
                book_changed = True
                return b
        if not book_changed:
            raise HTTPException(status_code=404, detail=f"Book with id {book_id} not found.")