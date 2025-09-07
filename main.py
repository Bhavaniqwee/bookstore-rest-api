import streamlit as st
import requests

BASE_URL = "http://127.0.0.1:5000"

st.title("📚 Bookstore Manager")

menu = ["Add Book", "View Books", "Update Book", "Delete Book"]
choice = st.sidebar.selectbox("Menu", menu)

# Add Book
if choice == "Add Book":
    title = st.text_input("Title")
    author = st.text_input("Author")
    price = st.number_input("Price", min_value=0.0)
    stock = st.number_input("Stock", min_value=0)
    if st.button("Add"):
        payload = {"title": title, "author": author, "price": price, "stock": stock}
        res = requests.post(f"{BASE_URL}/add", json=payload)
        st.success(res.json()["message"])

# View Books
elif choice == "View Books":
    res = requests.get(f"{BASE_URL}/view")
    if res.status_code == 200:
        books = res.json()
        st.table(books)
    else:
        st.error("Failed to fetch books")

# Update Book
elif choice == "Update Book":
    index = st.number_input("Book Index (starting from 0)", min_value=0)
    title = st.text_input("New Title")
    author = st.text_input("New Author")
    price = st.number_input("New Price", min_value=0.0)
    stock = st.number_input("New Stock", min_value=0)
    if st.button("Update"):
        payload = {"title": title, "author": author, "price": price, "stock": stock}
        res = requests.put(f"{BASE_URL}/update/{index}", json=payload)
        st.write(res.json())

# Delete Book
elif choice == "Delete Book":
    index = st.number_input("Book Index (starting from 0)", min_value=0)
    if st.button("Delete"):
        res = requests.delete(f"{BASE_URL}/delete/{index}")
        st.write(res.json())
