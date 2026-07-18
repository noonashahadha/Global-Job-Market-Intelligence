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
print(df.head())


# Create dim_job DataFrame
dim_job = df[["job_title", "job_category"]].drop_duplicates()

print(dim_job.head())
print("\nTotal Unique Jobs:", len(dim_job))


# insert data into dim_job table
for index, row in dim_job.iterrows():
    cursor.execute(
        "INSERT INTO dim_job (job_title, job_category) VALUES (%s, %s)",
        (row["job_title"], row["job_category"])
    )

# save the changes to the database    
connection.commit()
print("\nData inserted into dim_job table successfully!")


# Close the cursor and connection
cursor.close()
connection.close()

print("\nConnection closed.")