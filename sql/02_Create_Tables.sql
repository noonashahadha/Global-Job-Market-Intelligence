USE global_job_market_db;

-- ==========================================
-- Dimension Table: Job
-- ==========================================
CREATE TABLE dim_job (
    job_id INT AUTO_INCREMENT PRIMARY KEY,
    job_title VARCHAR(100) NOT NULL,
    job_category VARCHAR(100) NOT NULL,
    UNIQUE (job_title, job_category)
);

-- ==========================================
-- Dimension Table: Employment
-- ==========================================
CREATE TABLE dim_employment (
    employment_id INT AUTO_INCREMENT PRIMARY KEY,
    experience_level VARCHAR(50) NOT NULL,
    employment_type VARCHAR(50) NOT NULL,
    work_setting VARCHAR(50) NOT NULL,
    UNIQUE (experience_level, employment_type, work_setting)
);

-- ==========================================
-- Dimension Table: Location
-- ==========================================
CREATE TABLE dim_location (
    location_id INT AUTO_INCREMENT PRIMARY KEY,
    employee_residence VARCHAR(100) NOT NULL,
    company_location VARCHAR(100) NOT NULL,
    UNIQUE (employee_residence, company_location)
);

-- ==========================================
-- Dimension Table: Company
-- ==========================================
CREATE TABLE dim_company (
    company_id INT AUTO_INCREMENT PRIMARY KEY,
    company_size CHAR(1) NOT NULL UNIQUE 
);

-- ==========================================
-- Dimension Table: Date
-- ==========================================
CREATE TABLE dim_date (
    date_id INT AUTO_INCREMENT PRIMARY KEY,
    work_year YEAR NOT NULL UNIQUE 
);

-- ==========================================
-- Fact Table
-- ==========================================
CREATE TABLE fact_jobs (
    fact_id INT AUTO_INCREMENT PRIMARY KEY,

    job_id INT NOT NULL,
    employment_id INT NOT NULL,
    location_id INT NOT NULL,
    company_id INT NOT NULL,
    date_id INT NOT NULL,

    salary DECIMAL(12,2) NOT NULL,
    salary_currency CHAR(3) NOT NULL,
    salary_in_usd DECIMAL(12,2) NOT NULL,

    FOREIGN KEY (job_id) REFERENCES dim_job(job_id),
    FOREIGN KEY (employment_id) REFERENCES dim_employment(employment_id),
    FOREIGN KEY (location_id) REFERENCES dim_location(location_id),
    FOREIGN KEY (company_id) REFERENCES dim_company(company_id),
    FOREIGN KEY (date_id) REFERENCES dim_date(date_id)
);