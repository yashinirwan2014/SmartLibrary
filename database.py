import os
import mysql.connector

def connect():
    return mysql.connector.connect(
        host=os.getenv("LIBRARY_DB_HOST", "localhost"),
        user=os.getenv("LIBRARY_DB_USER", "root"),
        password=os.getenv("LIBRARY_DB_PASSWORD", ""),
        database=os.getenv("LIBRARY_DB_NAME", "smart_library"))

def add_book(book_id, title, author, copies):
    if not title.strip() or not author.strip() or copies < 0:
        raise ValueError("Enter valid book details and a non-negative copy count.")
    db = connect()
    cur = db.cursor()
    try:
        cur.execute("INSERT INTO books VALUES (%s,%s,%s,%s)", (book_id, title.strip(), author.strip(), copies))
        db.commit()
    finally:
        cur.close()
        db.close()

def add_member(member_id, name):
    if not name.strip():
        raise ValueError("Member name cannot be blank.")
    db = connect()
    cur = db.cursor()
    try:
        cur.execute("INSERT INTO members VALUES (%s,%s)", (member_id, name.strip()))
        db.commit()
    finally:
        cur.close()
        db.close()

def search_books(term):
    db = connect()
    cur = db.cursor(dictionary=True)
    try:
        pattern = "%" + term.strip() + "%"
        cur.execute("SELECT * FROM books WHERE title LIKE %s OR author LIKE %s ORDER BY title", (pattern, pattern))
        return cur.fetchall()
    finally:
        cur.close()
        db.close()

def issue_book(book_id, member_id, issue_date):
    db = connect()
    cur = db.cursor()
    try:
        cur.execute("SELECT copies FROM books WHERE book_id=%s FOR UPDATE", (book_id,))
        book = cur.fetchone()
        if book is None or book[0] < 1:
            raise ValueError("Book missing or no copies available.")
        cur.execute("SELECT member_id FROM members WHERE member_id=%s", (member_id,))
        if cur.fetchone() is None:
            raise ValueError("Member does not exist.")
        cur.execute("UPDATE books SET copies=copies-1 WHERE book_id=%s", (book_id,))
        cur.execute("INSERT INTO issues (book_id,member_id,issue_date) VALUES (%s,%s,%s)", (book_id, member_id, issue_date))
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        cur.close()
        db.close()

def return_book(issue_id, return_date):
    db = connect()
    cur = db.cursor()
    try:
        cur.execute("SELECT book_id,return_date FROM issues WHERE issue_id=%s", (issue_id,))
        issue = cur.fetchone()
        if issue is None or issue[1] is not None:
            raise ValueError("Issue not found or already returned.")
        cur.execute("UPDATE issues SET return_date=%s WHERE issue_id=%s", (return_date, issue_id))
        cur.execute("UPDATE books SET copies=copies+1 WHERE book_id=%s", (issue[0],))
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        cur.close()
        db.close()