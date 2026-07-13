import sqlite3

DATABASE_NAME = "eventpulse.db"


def get_connection():
    """
    Creates and returns a SQLite database connection.
    """

    return sqlite3.connect(DATABASE_NAME)


def initialize_database():
    """
    Creates the automation history table
    if it does not already exist.
    """

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""

        CREATE TABLE IF NOT EXISTS automation_history (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            file_name TEXT NOT NULL,

            file_type TEXT NOT NULL,

            rule_name TEXT NOT NULL,

            destination TEXT NOT NULL,

            status TEXT NOT NULL,

            processed_at TEXT NOT NULL

        )

    """)

    connection.commit()

    connection.close()


def save_automation_result(

    file_name,
    file_type,
    rule_name,
    destination,
    status,
    processed_at

):
    """
    Saves one automation result.
    """

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""

        INSERT INTO automation_history (

            file_name,
            file_type,
            rule_name,
            destination,
            status,
            processed_at

        )

        VALUES (?, ?, ?, ?, ?, ?)

    """, (

        file_name,
        file_type,
        rule_name,
        destination,
        status,
        processed_at

    ))

    connection.commit()

    connection.close()

def get_total_records():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""

        SELECT COUNT(*)

        FROM automation_history

    """)

    total = cursor.fetchone()[0]

    connection.close()

    return total


def get_history(page=1, per_page=10):

    connection = get_connection()

    cursor = connection.cursor()

    offset = (page - 1) * per_page

    cursor.execute("""

        SELECT

            file_name,
            file_type,
            rule_name,
            destination,
            status,
            processed_at

        FROM automation_history

        ORDER BY id DESC

        LIMIT ?

        OFFSET ?

    """, (per_page, offset))

    history = cursor.fetchall()

    connection.close()

    return history


def get_dashboard_statistics():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM automation_history
    """)

    files_processed = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COUNT(*)
        FROM automation_history
        WHERE status='Success'
    """)

    automations_completed = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COUNT(*)
        FROM automation_history
        WHERE status='Skipped'
    """)

    files_skipped = cursor.fetchone()[0]

    cursor.execute("""
        SELECT
            destination,
            COUNT(*)

        FROM automation_history

        WHERE status='Success'

        GROUP BY destination

        ORDER BY COUNT(*) DESC

        LIMIT 1
    """)

    result = cursor.fetchone()

    if result:

        most_processed_type = result[0]

    else:

        most_processed_type = "-"

    connection.close()

    return {

        "files_processed": files_processed,

        "automations_completed": automations_completed,

        "files_skipped": files_skipped,

        "most_processed_type": most_processed_type

    }

def clear_history():
    """
    Removes all automation history.
    """

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""

        DELETE FROM automation_history

    """)

    connection.commit()

    connection.close()

def get_all_history():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""

        SELECT

            processed_at,
            file_name,
            file_type,
            rule_name,
            destination,
            status

        FROM automation_history

        ORDER BY id DESC

    """)

    history = cursor.fetchall()

    connection.close()

    return history