import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

class Visualizer:
    def __init__(self, df):
        self.df = df

    def plot_top_skills(self, n=10):
        skills = self.df['skills'].dropna().str.lower().str.split(",")
        skill_list = [s.strip() for sublist in skills for s in sublist if s.strip() != ""]
        top_skills = {}
        for s in skill_list:
            top_skills[s] = top_skills.get(s, 0) + 1
        sorted_skills = dict(sorted(top_skills.items(), key=lambda x: x[1], reverse=True)[:n])
        plt.figure(figsize=(8,6))
        plt.bar(sorted_skills.keys(), sorted_skills.values())
        plt.xticks(rotation=45)
        plt.title("Top Skills")
        plt.tight_layout()
        plt.show()

    def plot_jobs_by_location(self):
        plt.figure(figsize=(8,6))
        self.df['location'].value_counts().head(10).plot(kind='bar')
        plt.title("Jobs by Location")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()

    def plot_jobs_over_time(self):
        plt.figure(figsize=(8,6))
        self.df.groupby('date_posted').size().plot(kind='line', marker='o')
        plt.title("Jobs Over Time")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()

    def save_all_to_pdf(self, filename="job_report.pdf"):
        with PdfPages(filename) as pdf:
            # Top skills
            skills = self.df['skills'].dropna().str.lower().str.split(",")
            skill_list = [s.strip() for sublist in skills for s in sublist if s.strip() != ""]
            top_skills = {}
            for s in skill_list:
                top_skills[s] = top_skills.get(s, 0) + 1
            sorted_skills = dict(sorted(top_skills.items(), key=lambda x: x[1], reverse=True)[:10])
            plt.figure(figsize=(8,6))
            plt.bar(sorted_skills.keys(), sorted_skills.values())
            plt.xticks(rotation=45)
            plt.title("Top Skills")
            plt.tight_layout()
            pdf.savefig()
            plt.close()

            # Jobs by location
            plt.figure(figsize=(8,6))
            self.df['location'].value_counts().head(10).plot(kind='bar')
            plt.title("Jobs by Location")
            plt.xticks(rotation=45)
            plt.tight_layout()
            pdf.savefig()
            plt.close()

            # Jobs over time
            plt.figure(figsize=(8,6))
            self.df.groupby('date_posted').size().plot(kind='line', marker='o')
            plt.title("Jobs Over Time")
            plt.xticks(rotation=45)
            plt.tight_layout()
            pdf.savefig()
            plt.close()
