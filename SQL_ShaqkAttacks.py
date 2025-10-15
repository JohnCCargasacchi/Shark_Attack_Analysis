import pandas as pd
from sqlalchemy import create_engine
import pymysql

# Load the CSV
file_path = r"C:\\Users\\alpha\\Downloads\\Cleaned_Shark_Data3_Grouped.csv"
df = pd.read_csv(file_path)

# Optional: Drop any unnamed index columns
df = df.loc[:, ~df.columns.str.contains('^Unnamed')]

# Print shape for verification
print("Rows:", df.shape[0], "Columns:", df.shape[1])
print("Columns:", df.columns.tolist())

# Connect to MySQL (update with your credentials)
engine = create_engine("mysql+pymysql://root:Johncarlo48!@localhost/sharkprojectdb")

# Push to SQL - this will REPLACE the table if it exists
df.to_sql("SharkAttacks", con=engine, if_exists="append", index=False)

print("✅ Upload complete.")
