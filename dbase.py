import mysqlite3

import df_conn



def connect_data():
    conn = mysqlite3.connect("database/studydata.db")
    return conn

def create_table():
    conn = connect_data()

    conn.execute('''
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
    df = df_conn.read_data()
    conn = connect_data()

    df.to_sql('study_sessions', conn, if_exists='replace', index=False)

    conn.close()