import matplotlib.pyplot as plt
import pandas as pd

# Example data
data = {
    'Activity': ['Surfing', 'Swimming', 'Spearfishing', 'Body_Boarding',
                 'Wading', 'Snorkeling', 'Standing', 'Scuba_Diving', 'Fishing',
                'Treading Water', 'Body_Surfing', 'Other'],
    'Unprovoked Attacks': [486, 283, 126, 66, 57, 48, 46, 42, 34, 24, 23, 221]
}
df = pd.DataFrame(data)

# Bar chart
plt.figure(figsize=(10, 6))
bars = plt.barh(df['Activity'], df['Unprovoked Attacks'], color='orange')
plt.title('Top Activities Involved in Unprovoked Shark Attacks')
plt.xlabel('Number of Attacks')
plt.ylabel('Activity')
plt.gca().invert_yaxis()  # Most frequent at top

# 🔢 Add count labels next to each bar
for bar in bars:
    width = bar.get_width()
    plt.text(width + 5, bar.get_y() + bar.get_height() / 2,
             str(width), va='center', fontsize=9)

plt.tight_layout()
plt.savefig(r"C:\Users\alpha\unprovoked_activities_chart_v2.png")
plt.show()
