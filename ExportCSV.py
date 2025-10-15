import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("mysql+pymysql://root:Johncarlo48!@localhost/sharkprojectdb")

# Export both tables to CSV
df1 = pd.read_sql("SELECT * FROM SharkAttacks", con=engine)
df2 = pd.read_sql("SELECT * FROM AustralianSharkIncidents", con=engine)

df1.to_csv("SharkAttacks.csv", index=False)
df2.to_csv("AustralianSharkIncidents.csv", index=False)
