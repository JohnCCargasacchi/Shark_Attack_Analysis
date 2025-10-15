import pandas as pd
from sqlalchemy import create_engine
import sqlalchemy
import pymysql

# Load the Excel file
file_path = r"C:\\Users\\alpha\\Downloads\\Australian Shark-Incident Database Public Version.xlsx"
df = pd.read_excel(file_path, sheet_name="ASID")

# Clean column names
df.columns = df.columns.str.replace('.', '_')
df.rename(columns={
    'Provoked/unprovoked': 'Provoked_or_unprovoked',
    'Fish_speared?': 'Fish_speared',
    'Water_temperature_°C': 'Water_temperature_C',
    'Air_temperature_°C': 'Air_temperature_C',
    'People <3m': 'People_within_3m',
    'People 3-15m': 'People_within_3_15m',
    'Water_visability_m': 'Water_visibility_m'
}, inplace=True)

# Remove any unnamed index columns
df = df.loc[:, ~df.columns.str.contains('^Unnamed')]

print("Rows:", df.shape[0], "Columns:", df.shape[1])
print("Columns:", df.columns.tolist())

# Clean decimal fields
decimal_cols = [
    'Latitude', 'Longitude', 'Distance_to_shore_m', 'Depth_of_incident_m',
    'Water_temperature_C', 'Air_temperature_C', 'Total_water_depth_m',
    'Water_visibility_m', 'Victim_age', 'Time_in_water_min',
    'Shark_length_m', 'No_sharks'
]

for col in decimal_cols:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col].astype(str).str.replace(r'[^\d.-]', '', regex=True), errors='coerce')

# Connect to MySQL
engine = create_engine("mysql+pymysql://root:Johncarlo48!@localhost/sharkprojectdb")

# Upload to MySQL and create table with proper types
df.to_sql("AustralianSharkIncidents", con=engine, if_exists="replace", index=False, dtype={
    'UIN': sqlalchemy.types.Integer(),
    'Incident_month': sqlalchemy.types.Integer(),
    'Incident_year': sqlalchemy.types.Integer(),
    'Latitude': sqlalchemy.types.Float(),
    'Longitude': sqlalchemy.types.Float(),
    'Shark_length_m': sqlalchemy.types.Float(),
    'No_sharks': sqlalchemy.types.Float(),
    'Victim_age': sqlalchemy.types.Float(),
    'Depth_of_incident_m': sqlalchemy.types.Float(),
    'Time_in_water_min': sqlalchemy.types.Float(),
    'Water_temperature_C': sqlalchemy.types.Float(),
    'Air_temperature_C': sqlalchemy.types.Float(),
    'Total_water_depth_m': sqlalchemy.types.Float(),
    'Water_visibility_m': sqlalchemy.types.Float(),
    'Distance_to_shore_m': sqlalchemy.types.Float(),

    # Text / variable character columns
    'Victim_injury': sqlalchemy.types.String(100),
    'State': sqlalchemy.types.String(50),
    'Location': sqlalchemy.types.String(255),
    'Site_category': sqlalchemy.types.String(100),
    'Site_category_comment': sqlalchemy.types.Text(),
    'Shark_common_name': sqlalchemy.types.String(100),
    'Shark_scientific_name': sqlalchemy.types.String(100),
    'Shark_identification_method': sqlalchemy.types.Text(),
    'Shark_identification_source': sqlalchemy.types.Text(),
    'Basis_for_length': sqlalchemy.types.String(100),
    'Provoked_or_unprovoked': sqlalchemy.types.String(50),
    'Provocative_act': sqlalchemy.types.String(100),
    'Victim_activity': sqlalchemy.types.String(100),
    'Fish_speared': sqlalchemy.types.String(50),
    'Commercial_dive_activity': sqlalchemy.types.Text(),
    'Object_of_bite': sqlalchemy.types.String(100),
    'Present_at_time_of_bite': sqlalchemy.types.String(100),
    'Direction_first_strike': sqlalchemy.types.String(100),
    'Shark_behaviour': sqlalchemy.types.Text(),
    'Victim_aware_of_shark': sqlalchemy.types.String(10),
    'Shark_captured': sqlalchemy.types.String(100),
    'Injury_location': sqlalchemy.types.String(100),
    'Injury_severity': sqlalchemy.types.String(100),
    'Victim_gender': sqlalchemy.types.String(10),
    'Victim_clothing': sqlalchemy.types.String(100),
    'Clothing_coverage': sqlalchemy.types.String(100),
    'Dominant_clothing_colour': sqlalchemy.types.String(50),
    'Other_clothing_colour': sqlalchemy.types.String(50),
    'Clothing_pattern': sqlalchemy.types.String(100),
    'Fin_colour': sqlalchemy.types.String(100),
    'Diversionary_action_taken': sqlalchemy.types.Text(),
    'Diversionary_action_outcome': sqlalchemy.types.Text(),
    'People_within_3m': sqlalchemy.types.String(50),
    'People_within_3_15m': sqlalchemy.types.String(50),
    'Time_of_incident': sqlalchemy.types.String(50),
    'Spring_or_neap_tide': sqlalchemy.types.String(50),
    'Tidal_cycle': sqlalchemy.types.String(50),
    'Wind_condition': sqlalchemy.types.String(100),
    'Weather_condition': sqlalchemy.types.String(100),
    'Personal_protective_device': sqlalchemy.types.String(100),
    'Deterrent_brand_and_type': sqlalchemy.types.String(255),
    'Data_source': sqlalchemy.types.Text(),
    'Reference': sqlalchemy.types.Text()
})

print("✅ Upload complete and table created.")
