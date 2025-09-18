import requests
from bs4 import BeautifulSoup
from datetime import datetime
import pandas as pd

class JobScraper:
    def __init__(self, url, source="TimesJobs"):
        self.url = url
        self.source = source

    def fetch_page(self):
        headers = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(self.url, headers=headers)
        if response.status_code == 200:
            return response.text
        else:
            print(f"Failed to fetch page: {response.status_code}")
            return None

    def parse_jobs(self, html):
        soup = BeautifulSoup(html, "html.parser")
        job_cards = soup.find_all("li", class_="clearfix job-bx wht-shd-bx")
        jobs = []

        for card in job_cards:
            title_tag = card.find("h2", class_="heading-trun")
            company_tag = card.find("h3", class_="joblist-comp-name")
            location_tag = card.find("li", class_="location-tru")
            salary_tag = card.find("li", class_="srp-zindex salary")
            skills_tag = card.find("div", class_="more-skills-sections")
            date_tag = card.find("span", class_="sim-posted")

            title = title_tag.text.strip().replace("\n", " ") if title_tag else "Unknown"
            company = company_tag.text.strip() if company_tag else "Unknown"
            location = location_tag.get("title") if location_tag else "Unknown"
            salary = salary_tag.text.strip() if salary_tag else "Not disclosed"

            # skills
            skills = []
            if skills_tag:
                skills = [s.text.strip().lower() for s in skills_tag.find_all("span")]
            skills_str = ", ".join(skills)

            # date posted
            date_posted = datetime.today().date()
            if date_tag:
                date_text = date_tag.text.strip().lower()
                if "today" in date_text or "few" in date_text:
                    date_posted = datetime.today().date()
                elif "day" in date_text:
                    try:
                        days = int(date_text.split()[0])
                        date_posted = (datetime.today() - pd.Timedelta(days=days)).date()
                    except:
                        date_posted = datetime.today().date()

            jobs.append({
                "title": title,
                "company": company,
                "location": location,
                "salary": salary,
                "skills": skills_str,
                "date_posted": date_posted,
                "source": self.source
            })

        return jobs
