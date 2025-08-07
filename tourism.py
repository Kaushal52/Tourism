import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load and clean data
file_path = "/Users/kaushalkhatu/Desktop/KAUSHAL/DATA ANALYSIS/Travel/travel.xlsx"
df = pd.read_excel(file_path)
df = df.drop(columns=['Health_Safety_Concerns'])  # drop irrelevant
df = df.drop_duplicates()

# Save cleaned file
df.to_csv("/Users/kaushalkhatu/Desktop/KAUSHAL/DATA ANALYSIS/Travel/travel_clean.csv", index=False)

# Convert budget and cost columns to numerical (if in range format)
def parse_budget(val):
    try:
        if isinstance(val, str) and '-' in val:
            low, high = map(float, val.split('-'))
            return (low + high) / 2
        return float(val)
    except:
        return None

for col in ['Budget_Min', 'Budget_Max', 'Cost']:
    df[col] = df[col].apply(parse_budget)

# Create review level (for cultural satisfaction metric)
review_map = {'Poor': 1, 'Average': 2, 'Good': 3, 'Excellent': 4}
df['Review_Score'] = df['User_Reviews'].map(review_map)

# Identify cost-review mismatch (cultural gap indicator)
gap_df = df[(df['Cost'] > df['Cost'].mean()) & (df['Review_Score'] < 3)]
print("Potential cultural or expectation gaps:\n", gap_df[['Destination', 'Cost', 'User_Reviews']])

# Key Plots for AI-driven Insights
def plot_bar(title, data, xlabel, ylabel):
    plt.figure(figsize=(12, 6))
    data.plot(kind='bar')
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

# 1. Cost by Destination
plot_bar("Average Cost by Destination", df.groupby('Destination')['Cost'].mean().sort_values(ascending=False), 'Destination', 'Avg Cost')

# Clean and standardize user reviews
df['User_Reviews'] = df['User_Reviews'].astype(str).str.strip().str.capitalize()

# Safe countplot
sns.countplot(x='User_Reviews', data=df, order=df['User_Reviews'].value_counts().index)
plt.title('User Review Distribution')
plt.ylabel('Count')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 3. Budget vs Cost by Travel Type
df.groupby('Travel_Type')[['Budget_Min', 'Budget_Max', 'Cost']].mean().plot(kind='bar', figsize=(14, 6))
plt.title('Budget & Cost by Travel Type')
plt.ylabel('Value')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 4. Cuisine Preference vs Cost
plot_bar("Average Cost by Cuisine", df.groupby('Cuisine')['Cost'].mean().sort_values(ascending=False), 'Cuisine', 'Avg Cost')

# 5. Boxplot for Outlier Detection
sns.boxplot(data=df[['Budget_Min', 'Budget_Max', 'Cost']])
plt.title('Boxplot for Budget & Cost')
plt.show()

# 6. Correlation Heatmap
sns.heatmap(df[['Budget_Min', 'Budget_Max', 'Cost', 'Review_Score']].corr(), annot=True, cmap='coolwarm')
plt.title('Correlation Matrix')
plt.show()





















