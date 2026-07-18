import pymysql
import pandas as pd


# Connect to MySQL
connection = pymysql.connect(
    host="localhost",
    user="root",
    password="Mysqlnoona@2001",
    database="global_job_market_db"
)

print("Connected successfully!")

# Create a cursor object
cursor = connection.cursor()


# read the CSV file
df = pd.read_csv("data/jobs_in_data.csv")
print("\nData loaded successfully!")


# Create dim_employment DataFrame
dim_employment = df[[
        "experience_level",
        "employment_type",
        "work_setting"
    ]].drop_duplicates()

print(dim_employment.head())
print("\nTotal Unique Employment Records:", len(dim_employment))


# insert data into dim_employment 
for index, row in dim_employment.iterrows():
    cursor.execute(
        "INSERT INTO dim_employment (experience_level, employment_type, work_setting) VALUES (%s, %s, %s)",
        (row["experience_level"], row["employment_type"], row["work_setting"])
    )

# save the changes to the database    
connection.commit()
print("\nData inserted into dim_employment successfully!")


# Close the cursor and connection
cursor.close()
connection.close()

print("\nConnection closed.")