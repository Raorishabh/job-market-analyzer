import mysql.connector

class Database:
    def __init__(self, host="localhost", user="root", password="", database="job_market"):
        self.conn = mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            database=database
        )
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS jobs (
                id INT AUTO_INCREMENT PRIMARY KEY,
                title VARCHAR(255),
                company VARCHAR(255),
                location VARCHAR(255),
                salary VARCHAR(255),
                skills TEXT,
                date_posted DATE,
                source VARCHAR(100)
            )
        """)
        self.conn.commit()

    def job_exists(self, title, company, location):
        query = """
            SELECT id FROM jobs
            WHERE title = %s AND company = %s AND location = %s
        """
        self.cursor.execute(query, (title, company, location))
        return self.cursor.fetchone() is not None

    def insert_job(self, title, company, location, salary, skills, date_posted, source):
        query = """
            INSERT INTO jobs (title, company, location, salary, skills, date_posted, source)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        self.cursor.execute(query, (title, company, location, salary, skills, date_posted, source))
        self.conn.commit()

    def close(self):
        self.cursor.close()
        self.conn.close()
