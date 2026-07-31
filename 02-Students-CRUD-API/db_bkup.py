import mysql.connector

def get_connection():
    print("👉 Attempting to connect to MySQL safely...")
    mysql_connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Root@111213",
        database="pydb"
    )
    return mysql_connection

def create_table():
    print("👉 Attempting to create table...")
    connection = get_connection()
    print("👉 Got Connection...")
    cursor = connection.cursor()

    query = """
        CREATE TABLE IF NOT EXISTS STUDENTS(
            ID INT NOT NULL AUTO_INCREMENT,
            NAME VARCHAR(255) NOT NULL,
            COURSE VARCHAR(255) NOT NULL,
            FEE DECIMAL NOT NULL,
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
        query = """
        INSERT INTO STUDENTS(NAME, COURSE,FEE)
        VALUES(%s, %s, %s)
        )
        """
        cursor.execute(query, (student.name,student.course,student.fee))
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
