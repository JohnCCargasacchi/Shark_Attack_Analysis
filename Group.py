import pandas as pd

# Load the original shark attack dataset
input_file = r"C:\\Users\\alpha\\Downloads\\Cleaned_Shark_Data3 - Cleaned_Shark_Data3 (2).csv"
df = pd.read_csv(input_file)

# Define mapping logic to group similar activities
def simplify_activity(activity):
    if pd.isna(activity):
        return 'Other'
    a = activity.lower()
    if 'surfing' in a and 'body' not in a:
        return 'Surfing'
    elif 'body board' in a or 'boogie' in a:
        return 'Body_Boarding'
    elif 'swimming' in a:
        return 'Swimming'
    elif 'wading' in a:
        return 'Wading'
    elif 'snorkel' in a:
        return 'Snorkeling'
    elif 'scuba' in a:
        return 'Scuba_Diving'
    elif 'spear' in a:
        return 'Spearfishing'
    elif 'stand' in a:
        return 'Standing'
    elif 'tread' in a:
        return 'Treading Water'
    elif 'fish' in a:
        return 'Fishing'
    elif 'body surf' in a:
        return 'Body_Surfing'
    else:
        return 'Other'

# Apply the mapping to create a new column for grouped activities
df['activity_grouped'] = df['activity'].apply(simplify_activity)

# Define mapping logic to group species

def group_species(species):
    if pd.isna(species):
        return 'Unknown'
    s = species.lower()
    if 'white' in s:
        return 'White shark'
    elif 'tiger' in s:
        return 'Tiger shark'
    elif 'bull' in s:
        return 'Bull shark'
    else:
        return species  # Leave others as-is

# Apply species grouping logic
df['species_grouped'] = df['species'].apply(group_species)

# Save the updated DataFrame to a new CSV file
output_file = r"C:\\Users\\alpha\\Downloads\\Cleaned_Shark_Data3_Grouped.csv"
df.to_csv(output_file, index=False)

print(f"✅ Grouped CSV saved to: {output_file}")
