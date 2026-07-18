# 🌍 Global Job Market Intelligence

## 📌 Project Overview

The **Global Job Market Intelligence** project is an end-to-end data analytics solution that explores the global data job market using real-world job posting data.

The project demonstrates the complete analytics workflow, including data cleaning with Python, database design using a MySQL Star Schema, ETL processing, SQL analysis, and interactive dashboard development in Power BI.

The objective is to transform raw job market data into meaningful business insights that support data-driven decision-making.

---

## 🎯 Business Problem

Understanding the global job market is essential for job seekers, recruiters, companies, and career advisors.

This project answers important business questions such as:

- Which countries offer the highest salaries?
- Which experience levels earn the highest salaries?
- Which job roles are most in demand?
- How common is remote work?
- Which company sizes pay the highest salaries?
- How have hiring patterns changed over time?

The final solution enables users to explore these insights through an interactive Power BI dashboard.

---

# 📊 Dataset Information

| Property | Value |
|----------|-------|
| Dataset | jobs_in_data.csv |
| Domain | Global Data Jobs |
| Records | 9,355 |
| Columns | 12 |

The dataset contains information about global data-related job postings, including salaries, experience levels, employment types, company sizes, work settings, and geographic locations.

---

# 📖 Dataset Dictionary

| Column | Description |
|---------|-------------|
| work_year | Year the job was posted |
| experience_level | Employee experience level |
| employment_type | Employment type |
| job_title | Job title |
| salary | Original salary |
| salary_currency | Salary currency |
| salary_in_usd | Salary converted to USD |
| employee_residence | Employee's country of residence |
| remote_ratio | Percentage of remote work |
| company_location | Company's country |
| company_size | Company size |
| work_setting | Work setting (Remote, Hybrid, On-site) |

---

# 🛠️ Tools & Technologies

- Python
- Pandas
- PyMySQL
- MySQL
- SQL
- Power BI
- Git
- GitHub

---

# 🏗️ Database Design

This project uses a **Star Schema** to optimize analytical queries and Power BI reporting.

### Fact Table

- `fact_jobs`

### Dimension Tables

- `dim_job`
- `dim_company`
- `dim_location`
- `dim_employment`
- `dim_date`

### Star Schema

```
                dim_job
                   |
dim_company --- fact_jobs --- dim_location
                   |
          dim_employment
                   |
               dim_date
```

### Why Star Schema?

- Optimized for analytical reporting
- Faster SQL queries
- Reduced data redundancy
- Simplified joins between tables
- Better Power BI performance
- Easy to maintain and extend

---

# 🔄 ETL Process

The project follows an ETL (Extract, Transform, Load) workflow:

### Extract

- Imported the dataset `jobs_in_data.csv` using Python.

### Transform

- Cleaned and validated the data.
- Standardized data formats.
- Created dimension tables.
- Generated surrogate keys.

### Load

- Loaded the transformed data into MySQL.
- Built the Star Schema.
- Connected Power BI to MySQL.

---

# 📈 Dashboard

The Power BI dashboard contains four interactive pages:

## Executive Overview

Provides a high-level summary of the global job market using KPIs and hiring trends.

## Salary Analysis

Explores salary distributions across job roles, experience levels, company sizes, and employment types.

## Geographic Analysis

Analyzes hiring activity and salary differences across countries using maps and ranking visualizations.

## Company & Employment Insights

Examines employment types, work settings, salary distributions, and company characteristics using interactive visualizations and a decomposition tree.

---

# 💡 Key Insights

Some important insights generated from the analysis include:

- Senior and Executive positions receive the highest salaries.
- Full-time employment dominates the global data job market.
- Remote work represents a significant portion of job opportunities.
- Salary levels vary considerably across countries.
- Larger companies generally provide higher salaries than smaller organizations.

---

# 📁 Project Structure

```text
Global_Job_Market_Intelligence/
│
├── data/
│   └── jobs_in_data.csv
│
├── sql/
│   ├── 01_Create_Database.sql
│   ├── 02_Create_Tables.sql
│   └── 03_Verification_Queries.sql
│   
├── Python/
│   ├── 1_Dataset_Profiling.ipynb
│   ├── 2_Load_Dim_Job.py
│   ├── ...
|
|
├── PowerBI/
│   └── Global_Job_Market.pbix
│
├── screenshots/
│   ├── 1_Executive_Overview.png
│   ├── 2_Salary_Analysis.png
│   ├── 3_Geographic_Analysis.png
│   └── 4_Company_Employment_Insights.png
│
├── README.md
└── .gitignore
```

---

# 📷 Dashboard Preview

## Executive Overview

![Executive Overview](screenshots/1_Executive_Overview.png)

## Salary Analysis

![Salary Analysis](screenshots/2_Salary_Analysis.png)

## Geographic Analysis

![Geographic Analysis](screenshots/3_Geographic_Analysis.png)

## Company & Employment Insights

![Company & Employment Insights](screenshots/4_Company_Employment_Insights.png)

---

# 🚀 How to Run This Project

1. Clone this repository.
2. Install the required Python libraries.
3. Create the MySQL database.
4. Execute the SQL scripts to build the Star Schema.
5. Run the Python ETL scripts.
6. Open the Power BI (.pbix) file.
7. Refresh the data connection if required.

---

# 📌 Future Improvements

- Add more recent job market datasets.
- Automate the ETL pipeline.
- Publish the dashboard using Power BI Service.
- Implement predictive analytics for salary forecasting.

---

# 👤 Author

**Noona Shahadha E**

🔗 LinkedIn: https://www.linkedin.com/in/noona-shahadha-e