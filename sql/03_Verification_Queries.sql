-- Check Row Counts

SELECT COUNT(*) AS dim_job_count
FROM dim_job;

SELECT COUNT(*) AS dim_employment_count
FROM dim_employment;

SELECT COUNT(*) AS dim_location_count
FROM dim_location;

SELECT COUNT(*) AS dim_company_count
FROM dim_company;

SELECT COUNT(*) AS dim_date_count
FROM dim_date;

SELECT COUNT(*) AS fact_jobs_count
FROM fact_jobs;

-- Verify Star Schema

SELECT
    f.fact_id,
    j.job_title,
    j.job_category,
    e.experience_level,
    e.employment_type,
    e.work_setting,
    l.employee_residence,
    l.company_location,
    c.company_size,
    d.work_year,
    f.salary,
    f.salary_currency,
    f.salary_in_usd
FROM fact_jobs f
JOIN dim_job j
    ON f.job_id = j.job_id
JOIN dim_employment e
    ON f.employment_id = e.employment_id
JOIN dim_location l
    ON f.location_id = l.location_id
JOIN dim_company c
    ON f.company_id = c.company_id
JOIN dim_date d
    ON f.date_id = d.date_id
ORDER BY f.fact_id
LIMIT 10;

-- Verify Total Joined Records

SELECT COUNT(*) AS total_records
FROM fact_jobs f
JOIN dim_job j
    ON f.job_id = j.job_id
JOIN dim_employment e
    ON f.employment_id = e.employment_id
JOIN dim_location l
    ON f.location_id = l.location_id
JOIN dim_company c
    ON f.company_id = c.company_id
JOIN dim_date d
    ON f.date_id = d.date_id;