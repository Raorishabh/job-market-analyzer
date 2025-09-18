from scraper import JobScraper
from database import Database
from analyzer import Analyzer
from visualizer import Visualizer
import pandas as pd

# Step 1: Scrape
url = "https://www.timesjobs.com/candidate/job-search.html?searchType=personalizedSearch&from=submit&txtKeywords=python&txtLocation=gurgaon"
scraper = JobScraper(url)

html = scraper.fetch_page()
jobs = scraper.parse_jobs(html)

print(f"Found {len(jobs)} jobs.")

# Step 2: Insert into DB
db = Database(password="Sarpanch@2003")
inserted, skipped = 0, 0

for job in jobs:
    if db.job_exists(job["title"], job["company"], job["location"]):
        print(f"Skipping duplicate: {job['title']} at {job['company']}")
        skipped += 1
    else:
        db.insert_job(
            job["title"], job["company"], job["location"],
            job["salary"], job["skills"], job["date_posted"], job["source"]
        )
        inserted += 1

db.close()
print(f"\n✅ Inserted {inserted} new jobs, Skipped {skipped} duplicates.")

# Step 3: Analyze
analyzer = Analyzer(password="Sarpanch@2003")
df = analyzer.load_data()

print("\n📊 Top Skills:")
print(analyzer.top_skills(df))
print("\n🏢 Top Companies:")
print(analyzer.top_companies(df))
print("\n📍 Jobs by Location:")
print(analyzer.jobs_by_location(df))
print("\n📅 Jobs Over Time:")
print(analyzer.jobs_over_time(df))

# Save CSV
df.to_csv("cleaned_jobs.csv", index=False)
print("✅ CSV saved: cleaned_jobs.csv")

analyzer.close()

# Step 4: Visualize
viz = Visualizer(df)
print("\n📊 Generating Charts and Report...")
viz.plot_top_skills(10)
viz.plot_jobs_by_location()
viz.plot_jobs_over_time()
viz.save_all_to_pdf("job_report.pdf")
print("✅ Report saved: job_report.pdf")
