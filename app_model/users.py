
from pathlib import Path
import bcrypt 
import sqlite3


def hash_password(password):
    #Hash the password
        binary_password = password.encode('utf-8') #convert the password to bytes
        salt = bcrypt.gensalt() #generate 
        hashed_password = bcrypt.hashpw(binary_password, salt)
        return(hashed_password.decode('utf-8'))


def is_valid_password(password, hashed_password):
      return bcrypt.checkpw(password.encode('utf-8'),hashed_password.encode('utf-8'))

import bcrypt

def add_user_to_db(conn, username, password):

    hashed_password = bcrypt.hashpw(
        password.encode(),
        bcrypt.gensalt()
    ).decode()

    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO users (username, password_hash)
        VALUES (?, ?)
    """, (username, hashed_password))

    conn.commit()

def register(conn,username,password):
      #Add a new user to the database. Returns (True or False, a message).
      username = username.strip()
      if username == "" or "," in username:
            return False, "username cannot be empty or contain commas."
      if len(password) < 6:
            return False, "Password must be at least 6 characters long."
      add_user_to_db(conn, username, password)
      return True, "User registered successfully."

def get_user_by_username(conn, username):
      """"Retrieve a user by username. Returns (id, username, password_hash) or None."""
      cursor = conn.cursor()
      cursor.execute("SELECT * FROM users WHERE username =?", (username,))
      return cursor.fetchone()

def login_user(conn,username,password):
      """"Check a username and password. Returns (True or False, a message). """
      id, user_name, hash_password = get_user_by_username(conn, username)
      if user_name is None:
            return False, "User not found"
      if is_valid_password(password, hash_password):
            return True, "Welcome Back!"
      return False, "Wrong username or password."