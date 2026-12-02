import sqlite3
import pandas as pd



def connect_data():
    conn = sqlite3.connect("database/studydata.db")
    return conn

def create_table():
    conn = connect_data()
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS study_sessions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            start_time TEXT,
            subject TEXT,
            duration_minutes INTEGER,
            distractions_number INTEGER,
            location TEXT
        )
    ''')
    conn.commit()
    conn.close()


def load_from_csv():
    conn = connect_data()

    df = pd.read_csv("data/data.csv")

    df.to_sql("study_sessions", conn, if_exists="replace", index=False)
    conn.close()


def get_data():
    conn = connect_data()
    df = pd.read_sql("SELECT * FROM study_sessions", conn)
    conn.close()
    return df