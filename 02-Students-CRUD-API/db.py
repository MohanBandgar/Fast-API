import mysql.connector
import pymysql


def get_connection():
    print("👉 Attempting to connect to MySQL safely...")
    mysql_connection = pymysql.connect(
        host="localhost",
        user="root",
        password="Root@111213",
        database="pydb",
        autocommit=True,
        cursorclass = pymysql.cursors.DictCursor
    )
    return mysql_connection

def create_table():
    print("👉 Attempting to create table...")
    connection = get_connection()
    print("👉 Got Connection...")
    cursor = connection.cursor()

    # FIX 1 & 2: Removed the trailing comma after FEE, added PRIMARY KEY constraint, and specified DECIMAL precision
    query = """
        CREATE TABLE IF NOT EXISTS STUDENTS(
            ID INT NOT NULL AUTO_INCREMENT,
            NAME VARCHAR(255) NOT NULL,
            COURSE VARCHAR(255) NOT NULL,
            FEE DECIMAL(10, 2) NOT NULL,
            PRIMARY KEY (ID)
        )
    """
    cursor.execute(query)
    connection.commit()
    cursor.close()
    connection.close()
    print("Successfully created table")


def create_student(student):
    connection = get_connection()
    cursor = connection.cursor()

    # FIX 3: Removed the stray trailing parenthesis after VALUES block
    query = """
        INSERT INTO STUDENTS(NAME, COURSE, FEE)
        VALUES (%s, %s, %s)
    """
    cursor.execute(query, (student.name, student.course, student.fee))
    connection.commit()
    cursor.close()
    connection.close()
    return {"message": "Student created successfully"}


def get_students():
    connection = get_connection()
    cursor = connection.cursor()
    query = "SELECT * FROM STUDENTS"
    cursor.execute(query)
    students = cursor.fetchall()
    cursor.close()
    connection.close()
    return students
