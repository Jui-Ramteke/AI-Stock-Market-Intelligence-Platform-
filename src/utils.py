import sqlite3
import pandas as pd

# =====================================================
# DATABASE CONNECTION
# =====================================================

def connect_db():

    conn = sqlite3.connect(
        "database/watchlist.db",
        check_same_thread=False
    )

    return conn

# =====================================================
# CREATE TABLE
# =====================================================

def create_watchlist_table():

    conn = connect_db()

    cursor = conn.cursor()

    cursor.execute("""

        CREATE TABLE IF NOT EXISTS watchlist (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            ticker TEXT UNIQUE

        )

    """)

    conn.commit()

    conn.close()

# =====================================================
# ADD STOCK
# =====================================================

def add_to_watchlist(ticker):

    conn = connect_db()

    cursor = conn.cursor()

    try:

        cursor.execute(
            "INSERT INTO watchlist (ticker) VALUES (?)",
            (ticker.upper(),)
        )

        conn.commit()

        success = True

    except:

        success = False

    conn.close()

    return success

# =====================================================
# GET WATCHLIST
# =====================================================

def get_watchlist():

    conn = connect_db()

    query = """
        SELECT * FROM watchlist
    """

    df = pd.read_sql(
        query,
        conn
    )

    conn.close()

    return df

# =====================================================
# DELETE STOCK
# =====================================================

def remove_from_watchlist(ticker):

    conn = connect_db()

    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM watchlist WHERE ticker = ?",
        (ticker.upper(),)
    )

    conn.commit()

    conn.close()