import pandas as pd
import mysql.connector

class Analyzer:
    def __init__(self, host="localhost", user="root", password="", database="job_market"):
        self.conn = mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            database=database
        )

    def load_data(self):
        query = "SELECT title, company, location, salary, skills, date_posted, source FROM jobs"
        df = pd.read_sql(query, self.conn)
        return df

    def top_skills(self, df, n=10):
        all_skills = df['skills'].dropna().str.lower().str.split(",")
        skill_list = [s.strip() for sublist in all_skills for s in sublist if s.strip() != ""]
        return pd.Series(skill_list).value_counts().head(n)

    def top_companies(self, df, n=10):
        return df['company'].str.strip().value_counts().head(n)

    def jobs_by_location(self, df):
        return df['location'].str.strip().value_counts()

    def jobs_over_time(self, df):
        return df.groupby('date_posted').size()

    def close(self):
        self.conn.close()
