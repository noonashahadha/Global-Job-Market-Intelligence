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


# Create dim_date DataFrame
dim_date = df[["work_year"]].drop_duplicates()

print(dim_date.head())
print("\nTotal Unique Date Records:", len(dim_date))


# insert data into dim_date 
for index, row in dim_date.iterrows():

    cursor.execute(
        """
        INSERT INTO dim_date(work_year) VALUES (%s)
        """,
        (row["work_year"]))


# save the changes to the database    
connection.commit()
print("\nData inserted into dim_date successfully!")


# Close the cursor and connection
cursor.close()
connection.close()

print("\nConnection closed.")