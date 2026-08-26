import json
import os

FILE_PATH = "C:/Users/ILEH/Documents/GITHUB/python-backend-project/data/books.json"

def save_books(books):
    with open(FILE_PATH, "w") as file:
        json.dump(books, file, indent=4)


def load_books():
    if not os.path.exists(FILE_PATH):
        return None

    try:
        with open(FILE_PATH, "r") as file:
            return json.load(file)

    except(json.JSONDecodeError, OSError):
        return None


    
