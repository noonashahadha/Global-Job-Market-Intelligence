import pymysql
import pandas as pd


# Connect to MySQL
connection = pymysql.connect(
    host="localhost",
    user="root",
    password="Mysqlnoona@2001",
    database="global_job_market_db"
)

# Create a cursor object
cursor = connection.cursor()

print("Connected successfully!")


# read the CSV file
df = pd.read_csv("data/jobs_in_data.csv")
print("\nData loaded successfully!")


# Load Fact Table
for index, row in df.iterrows():
    
    # job Lookup
    cursor.execute(
        """
        SELECT job_id
        FROM dim_job
        WHERE job_title = %s
        AND job_category = %s
        """,
        (
            row["job_title"],
            row["job_category"]
        )
    )

    job_id = cursor.fetchone()[0]


    # Employment Lookup
    cursor.execute(
        """
        SELECT employment_id
        FROM dim_employment
        WHERE experience_level = %s
        AND employment_type = %s
        AND work_setting = %s
        """,
        (
            row["experience_level"],
            row["employment_type"],
            row["work_setting"]
        )
    )

    employment_id = cursor.fetchone()[0]


    # Location Lookup
    cursor.execute(
        """
        SELECT location_id
        FROM dim_location
        WHERE employee_residence = %s
        AND company_location = %s
        """,
        (
            row["employee_residence"],
            row["company_location"]
        )
    )

    location_id = cursor.fetchone()[0]

    
    # Company Lookup
    cursor.execute(
        """
        SELECT company_id
        FROM dim_company
        WHERE company_size = %s
        """,
        (
            row["company_size"],
        )
    )

    company_id = cursor.fetchone()[0]

    
    # Date Lookup
    cursor.execute(
        """
        SELECT date_id
        FROM dim_date
        WHERE work_year = %s
        """,
        (
            row["work_year"],
        )
    )

    date_id = cursor.fetchone()[0]
    

    # Insert into fact table
    cursor.execute(
        """
        INSERT INTO fact_jobs
        (
            job_id,
            employment_id,
            location_id,
            company_id,
            date_id,
            salary,
            salary_currency,
            salary_in_usd
        )
        VALUES
        (%s, %s, %s, %s, %s, %s, %s, %s)
        """,
        (
            job_id,
            employment_id,
            location_id,
            company_id,
            date_id,
            row["salary"],
            row["salary_currency"],
            row["salary_in_usd"]
        )
    )


    # Progress Message
    if (index + 1) % 1000 == 0:
        print(f"{index + 1} records processed...")


# save the changes
connection.commit()
print("\nAll records inserted successfully!")


# Close the cursor and connection
cursor.close()
connection.close()

print("Connection closed.")
    



    


    