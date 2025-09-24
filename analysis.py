#analysis.py
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud

# Load dataset
df = pd.read_csv("metadata.csv", on_bad_lines="skip")

# Preview
print(df.head())       # first 5 rows
print(df.shape)        # (rows, columns)
print(df.info())       # data types & non-null counts

# Check missing values
print(df.isnull().sum())

# Summary statistics
print(df.describe())


# Handle missing values
# Example: drop rows missing 'title' or 'abstract'
df_clean = df.dropna(subset=['title', 'abstract'])

# Convert publish_time to datetime
df_clean['publish_time'] = pd.to_datetime(df_clean['publish_time'], errors='coerce')

# Extract year
df_clean['year'] = df_clean['publish_time'].dt.year

# Create abstract word count column
df_clean['abstract_word_count'] = df_clean['abstract'].apply(lambda x: len(str(x).split()))


# Count papers per year
year_counts = df_clean['year'].value_counts().sort_index()
plt.bar(year_counts.index, year_counts.values)
plt.title("Publications by Year")
plt.xlabel("Year")
plt.ylabel("Number of Papers")
plt.show()

# Top publishing journals
top_journals = df_clean['journal'].value_counts().head(10)
top_journals.plot(kind='bar', figsize=(10,5), color='skyblue')
plt.title("Top 10 Journals Publishing COVID-19 Research")
plt.ylabel("Paper Count")
plt.show()

# Word cloud for titles
text = " ".join(df_clean['title'].dropna().tolist())
wordcloud = WordCloud(width=800, height=400, background_color="white").generate(text)
plt.figure(figsize=(10,6))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis("off")
plt.show()

# Distribution by source_x
df_clean['source_x'].value_counts().plot(kind='pie', autopct='%1.1f%%', figsize=(6,6))
plt.title("Distribution of Papers by Source")
plt.show()