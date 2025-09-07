from flask import Flask, request, jsonify
import json
import os

app = Flask(__name__)
DB_FILE = "books.json"

# --- Helper functions ---
def load_books():
    if not os.path.exists(DB_FILE):
        return []
    with open(DB_FILE, "r") as f:
        return json.load(f)

def save_books(books):
    with open(DB_FILE, "w") as f:
        json.dump(books, f, indent=4)

# --- Routes ---
@app.route("/add", methods=["POST"])
def add_book():
    data = request.json
    books = load_books()
    book_id = len(books) + 1
    data["id"] = book_id
    books.append(data)
    save_books(books)
    return jsonify({"message": "Book added successfully", "book": data}), 201

@app.route("/view", methods=["GET"])
def view_books():
    return jsonify(load_books())

@app.route("/update/<int:book_id>", methods=["PUT"])
def update_book(book_id):
    books = load_books()
    for book in books:
        if book["id"] == book_id:
            data = request.json
            book.update(data)
            save_books(books)
            return jsonify({"message": "Book updated successfully", "book": book})
    return jsonify({"error": "Book not found"}), 404

@app.route("/delete/<int:book_id>", methods=["DELETE"])
def delete_book(book_id):
    books = load_books()
    new_books = [b for b in books if b["id"] != book_id]
    if len(new_books) == len(books):
        return jsonify({"error": "Book not found"}), 404
    save_books(new_books)
    return jsonify({"message": "Book deleted successfully"})

if __name__ == "__main__":
    app.run(debug=True, port=5000)
