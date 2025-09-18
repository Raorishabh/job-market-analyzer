📊 Job Market Analyzer  

🔍 Overview  
This project is an end-to-end Job Market Analytics pipeline built with Python and MySQL.  
It scrapes live job postings from TimesJobs, stores them in a relational database, analyzes hiring trends (skills, companies, locations, posting dates), and generates CSV + PDF reports with charts.  

It demonstrates strong skills in Python (OOP, Pandas, Matplotlib), SQL (MySQL), Web Scraping (BeautifulSoup), and Data Engineering pipelines.  

---
⚡ Features  
✅ Scrapes job listings from TimesJobs using BeautifulSoup  
✅ Stores jobs in MySQL database with duplicate handling  
✅ Cleans and analyzes data using Pandas
✅ Extracts insights:  
- Top skills in demand  
- Top hiring companies  
- Jobs by location  
- Jobs posted over time  
✅ Saves results to CSV & Excel 
✅ Generates PDF reports with charts

🛠 Tech Stack  
- Python 3 
- Libraries: requests, BeautifulSoup4, pandas, matplotlib, mysql-connector-python  
- Database: MySQL  
- Visualization: Matplotlib  

---

📂 Project Structure  
```bash
Job-Market-Analyzer/
├── main.py            # Orchestrates full pipeline
├── scraper.py         # Scrapes job data from TimesJobs
├── database.py        # Handles MySQL connection & storage
├── analyzer.py        # Analyzes and cleans job data
├── visualizer.py      # Creates charts & PDF report
├── cleaned_jobs.csv   # Sample dataset
├── job_report.pdf     # Sample PDF report
├── requirements.txt   # Dependencies
└── README.md          # Project documentation

⚙️ How to Run
1. Clone the repo
git clone https://github.com/your-username/job-market-analyzer.git
cd job-market-analyzer

2. Install dependencies
pip install -r requirements.txt

3. Setup MySQL
CREATE DATABASE job_market;

4. Run the pipeline
python main.py

🧑‍💻 Author
LinkedIn: https://www.linkedin.com/in/rishabhyadav003/
GitHub: Raorishabh
