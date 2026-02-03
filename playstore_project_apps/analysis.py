import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("googleplaystore.csv")

print("Original shape:", df.shape)
print(df.head())

# ---------------- DATA CLEANING ----------------
df = df.dropna()

# Clean Installs
df['Installs'] = df['Installs'].str.replace('+','').str.replace(',','')
df['Installs'] = df['Installs'].astype(int)

# Clean Price
df['Price'] = df['Price'].str.replace('$','')
df['Price'] = df['Price'].astype(float)

# Clean Size
df['Size'] = df['Size'].str.replace('M','')
df['Size'] = df['Size'].str.replace('k','')
df['Size'] = pd.to_numeric(df['Size'], errors='coerce')

print("After cleaning shape:", df.shape)

# ---------------- BASIC ANALYSIS ----------------
print("\nTop 10 Categories by number of apps:")
print(df['Category'].value_counts().head(10))

print("\nFree vs Paid apps:")
print(df['Type'].value_counts())

print("\nAverage Rating per Category (Top 10):")
print(df.groupby('Category')['Rating'].mean().sort_values(ascending=False).head(10))

print("\nTop 10 Apps by Installs:")
print(df.sort_values('Installs', ascending=False)[['App','Installs']].head(10))

print("\nTop 10 Highest Rated Apps:")
print(df.sort_values('Rating', ascending=False)[['App','Rating']].head(10))

# ---------------- EXTRA ANALYSIS ----------------
print("\nContent Rating Count:")
print(df['Content Rating'].value_counts())

print("\nAverage Installs by Category (Top 10):")
print(df.groupby('Category')['Installs'].mean().sort_values(ascending=False).head(10))

# ---------------- EXPORT CLEANED DATA ----------------
df.to_excel("cleaned_playstore.xlsx", index=False)

# ---------------- GRAPHS ----------------
plt.figure(figsize=(10,5))
sns.countplot(y=df['Category'], order=df['Category'].value_counts().index)
plt.title("Number of Apps per Category")
plt.show()

plt.figure(figsize=(6,4))
sns.scatterplot(x='Rating', y='Installs', data=df)
plt.title("Rating vs Installs")
plt.show()

df['Type'].value_counts().plot(kind='pie', autopct='%1.1f%%')
plt.title("Free vs Paid Apps")
plt.ylabel("")
plt.show()

plt.figure(figsize=(8,5))
sns.countplot(y=df['Content Rating'])
plt.title("Apps by Content Rating")
plt.show()

paid = df[df['Type'] == 'Paid']
plt.figure(figsize=(6,4))
sns.histplot(paid['Price'], bins=20)
plt.title("Price Distribution of Paid Apps")
plt.show()
