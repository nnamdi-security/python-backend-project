from library.data_storage import load_books, save_books

initial_books = [
    {
        "id": 1,
        "title": "Things Fall Apart",
        "author": "Chinua Achebe",
        "status": "on shelf"
    },
    {
        "id": 2,
        "title": "Purple Hibiscus",
        "author": "Chimamanda Adichie",
        "status": "borrowed"
    },
    {
        "id":3,
        "title": "The famished Road",
        "author": "Ben Okri",
        "status": "on shelf"
    },
    {
        "id": 4,
        "title": "Sozaboy",
        "author": "Ken Saro-Wiwa",
        "status": "on shelf"
    }, 
    {
        "id": 5,
        "title": "Jagua Nana",
        "author": "Cyprian Ekwensi",
        "status": "borrowed"
    },
    {
        "id": 6,
        "title": "The Joys of Motherhood",
        "author": "Buchi Emecheta",
        "status": "on shelf"
    },
    {
        "id": 7,
        "title": "Arrow of God",
        "author": "Chinua Achebe",
        "status": "on shelf"
    },
    {
        "id": 8,
        "title": "Stay With Me",
        "author": "Ayobami Adebayo",
        "status": "borrowed"
    },
    {
        "id": 9,
        "title": "The Fishermen",
        "author": "Chigozie Obioma",
        "status": "on shelf"
    },
    {
        "id": 10,
        "title": "Half of a Yellow Sun",
        "author": "Chimamanda Adichie",
        "status": "on shelf"
    }
]

books = load_books()

if books is None:
    books = initial_books
    save_books(books)


def get_all_books():
    return books


def get_one_book(book_id):
    for book in books:
        if book["id"] == book_id:
            return book

    return None    


def add_new_book(title, author, status):
    new_id = len(initial_books) + 1

    new_book = {
        "id": new_id,
        "title": title,
        "author": author,
        "status": status
    }

    initial_books.append(new_book)
    save_books(initial_books)

    return new_book