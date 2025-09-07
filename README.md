\# Bookstore REST API  



\## Project Overview  

The \*\*Bookstore REST API\*\* is a simple inventory management system for books.  

It provides a \*\*Flask-based backend\*\* for CRUD operations and a \*\*Streamlit-based frontend\*\* for easy interaction.  

The project demonstrates \*\*API development, frontend–backend communication, and JSON-based storage\*\*.  



\##  Features  

\- Add new books with title, author, price, and stock  

\- View all available books  

\- Update book details by ID  

\- Delete a book by ID  

\- Streamlit UI for easy interaction with the backend  



\##  Tech Stack  

\- \*\*Python 3.x\*\*  

\- \*\*Flask\*\* – REST API backend  

\- \*\*Streamlit\*\* – Frontend interface  

\- \*\*JSON\*\* – Data storage  

\- \*\*Requests library\*\* – API communication  



\##  Project Structure  



Elevate lab project/

│── main.py # Streamlit frontend

│── server.py # Flask backend API

│── books.json # JSON storage for book data

│── books.db # SQLite DB file

│── OutputImages/ # UI screenshots 

│── venv/ # Virtual environment 



\## Create virtual environment:



python -m venv venv

venv\\Scripts\\activate   # On Windows





\## Run the Flask backend:



python server.py





\## Run the Streamlit frontend:



streamlit run main.py



\##  API Endpoints



POST /add → Add a new book



GET /view → View all books



PUT /update/<id> → Update book by ID



DELETE /delete/<id> → Delete book by ID



