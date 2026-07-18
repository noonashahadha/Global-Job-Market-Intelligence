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


# Create dim_location DataFrame
dim_location = df[[
        "employee_residence",
        "company_location"
    ]].drop_duplicates()

print(dim_location.head())
print("\nTotal Unique Location Records:", len(dim_location))


# insert data into dim_location 
for index, row in dim_location.iterrows():

    cursor.execute(
        """
        INSERT INTO dim_location(employee_residence, company_location) VALUES (%s, %s)
        """,
        (
            row["employee_residence"],
            row["company_location"]
        ))


# save the changes to the database    
connection.commit()
print("\nData inserted into dim_location successfully!")


# Close the cursor and connection
cursor.close()
connection.close()

print("\nConnection closed.")