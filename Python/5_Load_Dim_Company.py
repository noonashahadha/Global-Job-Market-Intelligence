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


# Create dim_company DataFrame
dim_company = df[["company_size"]].drop_duplicates()

print(dim_company.head())
print("\nTotal Unique Company Records:", len(dim_company))


# insert data into dim_company 
for index, row in dim_company.iterrows():

    cursor.execute(
        """
        INSERT INTO dim_company(company_size) VALUES (%s)
        """,
        (row["company_size"]))


# save the changes to the database    
connection.commit()
print("\nData inserted into dim_company successfully!")


# Close the cursor and connection
cursor.close()
connection.close()

print("\nConnection closed.")