print(dir(sanni))
import sqlite3
from db import sanni
from configes import path_db

def init_db():
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(sanni.CREATE_TABLE)
    conn.commit()
    conn.close()

def get_all_chils():
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(sanni.SELECT_CHILS)
    result = cursor.fetchall()
    conn.close()
    return result

def add_chil(text):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(sanni.INSERT_CHILS, (text,))
    conn.commit()
    chil_id = cursor.lastrowid
    conn.close()
    return chil_id

def update_chil(chil_id, new_text):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(sanni.UPDATE_CHILS, (new_text, chil_id))
    conn.commit()
    conn.close()

def delete_chil(chil_id):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(sanni.DELETE_CHILS, (chil_id,))
    conn.commit()
    conn.close()