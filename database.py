import pymysql
from config import HOST, USER, PASSWORD, DATABASE


# ==========================
# Database Connection
# ==========================
def connect_database():
    return pymysql.connect(
        host=HOST,
        user=USER,
        password=PASSWORD,
        database=DATABASE
    )


# ==========================
# Students Table
# ==========================
def create_student_table():
    connection = connect_database()
    cursor = connection.cursor()

    query = """
    CREATE TABLE IF NOT EXISTS students (
        roll_no VARCHAR(20) PRIMARY KEY,
        name VARCHAR(100),
        department VARCHAR(100)
    )
    """

    cursor.execute(query)
    connection.commit()

    cursor.close()
    connection.close()


# ==========================
# Save Student
# ==========================
def save_student(roll_no, name, department):
    connection = connect_database()
    cursor = connection.cursor()

    query = """
    INSERT INTO students(
        roll_no,
        name,
        department
    )
    VALUES(%s,%s,%s)
    """

    cursor.execute(
        query,
        (roll_no, name, department)
    )

    connection.commit()

    cursor.close()
    connection.close()




# ==========================
# Check Student Exists
# ==========================
def check_roll_no_exists(roll_no):
    connection = connect_database()
    cursor = connection.cursor()

    query = """
    SELECT roll_no
    FROM students
    WHERE roll_no = %s
    """

    cursor.execute(query, (roll_no,))
    data = cursor.fetchone()

    cursor.close()
    connection.close()

    return data


# ==========================
# Marks Table
# ==========================
def create_marks_table():
    connection = connect_database()
    cursor = connection.cursor()

    query = """
    CREATE TABLE IF NOT EXISTS marks (
        roll_no VARCHAR(20) PRIMARY KEY,
        python_marks INT,
        dbms_marks INT,
        networking_marks INT,
        os_marks INT,
        web_marks INT,
        FOREIGN KEY (roll_no)
            REFERENCES students(roll_no)
    )
    """

    cursor.execute(query)
    connection.commit()

    cursor.close()
    connection.close()


# ==========================
# Insert Marks
# ==========================
def insert_marks(
    roll_no,
    python_marks,
    dbms_marks,
    networking_marks,
    os_marks,
    web_marks
):
    connection = connect_database()
    cursor = connection.cursor()

    query = """
    INSERT INTO marks (
        roll_no,
        python_marks,
        dbms_marks,
        networking_marks,
        os_marks,
        web_marks
    )
    VALUES (%s, %s, %s, %s, %s, %s)
    """

    cursor.execute(
        query,
        (
            roll_no,
            python_marks,
            dbms_marks,
            networking_marks,
            os_marks,
            web_marks
        )
    )

    connection.commit()

    cursor.close()
    connection.close()


# ==========================
# Check Marks Exists
# ==========================
def check_marks_exists(roll_no):
    connection = connect_database()
    cursor = connection.cursor()

    query = """
    SELECT roll_no
    FROM marks
    WHERE roll_no = %s
    """

    cursor.execute(query, (roll_no,))
    data = cursor.fetchone()

    cursor.close()
    connection.close()

    return data


# ==========================
# Result Table
# ==========================
def create_result_table():
    connection = connect_database()
    cursor = connection.cursor()

    query = """
    CREATE TABLE IF NOT EXISTS results (
        roll_no VARCHAR(20) PRIMARY KEY,
        total_marks INT,
        percentage FLOAT,
        grade VARCHAR(10),
        FOREIGN KEY (roll_no)
            REFERENCES students(roll_no)
    )
    """

    cursor.execute(query)
    connection.commit()

    cursor.close()
    connection.close()


# ==========================
# Get Student Marks
# ==========================
def get_marks(roll_no):
    connection = connect_database()
    cursor = connection.cursor()

    query = """
    SELECT *
    FROM marks
    WHERE roll_no = %s
    """

    cursor.execute(query, (roll_no,))
    data = cursor.fetchone()

    cursor.close()
    connection.close()

    return data


# ==========================
# Save Result
# ==========================
def save_result(
    roll_no,
    total_marks,
    percentage,
    grade
):
    connection = connect_database()
    cursor = connection.cursor()

    query = """
    INSERT INTO results (
        roll_no,
        total_marks,
        percentage,
        grade
    )
    VALUES (%s, %s, %s, %s)
    """

    cursor.execute(
        query,
        (
            roll_no,
            total_marks,
            percentage,
            grade
        )
    )

    connection.commit()

    cursor.close()
    connection.close()

    # ==========================
    # Phase 3.2 - Search Student
    # ==========================


def search_student(roll_no):
    connection = connect_database()
    cursor = connection.cursor()

    query = """
    SELECT *
    FROM students
    WHERE roll_no = %s
    """

    cursor.execute(
        query,
        (roll_no,)
    )

    data = cursor.fetchone()

    cursor.close()
    connection.close()

    return data

    # ==========================
    # Phase 3.2 - Search Marks
    # ==========================

def search_marks(roll_no):
        connection = connect_database()
        cursor = connection.cursor()

        query = """
        SELECT *
        FROM marks
        WHERE roll_no = %s
        """

        cursor.execute(
            query,
            (roll_no,)
        )

        data = cursor.fetchone()

        cursor.close()
        connection.close()

        return data


    # Phase 3.2 - Search Result


def search_result(roll_no):
        connection = connect_database()
        cursor = connection.cursor()

        query = """
        SELECT *
        FROM results
        WHERE roll_no = %s
        """

        cursor.execute(
            query,
            (roll_no,)
        )

        data = cursor.fetchone()

        cursor.close()
        connection.close()

        return data

# Get All Students

def get_all_students():

    connection = connect_database()
    cursor = connection.cursor()

    query = """
    SELECT *
    FROM students
    ORDER BY roll_no
    """

    cursor.execute(query)

    data = cursor.fetchall()

    cursor.close()
    connection.close()

    return data

# Update Student

def update_student(
    roll_no,
    name,
    department
):

    connection = connect_database()
    cursor = connection.cursor()

    query = """
    UPDATE students
    SET
        name=%s,
        department=%s
    WHERE
        roll_no=%s
    """

    cursor.execute(
        query,
        (
            name,
            department,
            roll_no
        )
    )

    connection.commit()

    cursor.close()
    connection.close()

    # ==========================
    # Delete Student
    # ==========================

def delete_student(roll_no):
        connection = connect_database()
        cursor = connection.cursor()

        # Delete Result First
        cursor.execute(
            "DELETE FROM results WHERE roll_no=%s",
            (roll_no,)
        )

        # Delete Marks
        cursor.execute(
            "DELETE FROM marks WHERE roll_no=%s",
            (roll_no,)
        )

        # Delete Student
        cursor.execute(
            "DELETE FROM students WHERE roll_no=%s",
            (roll_no,)
        )

        connection.commit()

        cursor.close()
        connection.close()

