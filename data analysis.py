import matplotlib.pyplot as plt
from collections import Counter
from wordcloud import WordCloud

# Publications by year
year_counts = df_clean['year'].value_counts().sort_index()
plt.bar(year_counts.index, year_counts.values)
plt.title("Publications by Year")
plt.xlabel("Year")
plt.ylabel("Count")
plt.show()

# Top journals
top_journals = df_clean['journal'].value_counts().head(10)
top_journals.plot(kind='bar')
plt.title("Top 10 Journals")
plt.show()

# Word frequency in titles
all_titles = " ".join(df_clean['title'].dropna().astype(str))
word_freq = Counter(all_titles.lower().split())

# WordCloud
wordcloud = WordCloud(width=800, height=400, background_color="white").generate(all_titles)
plt.imshow(wordcloud, interpolation="bilinear")
plt.axis("off")
plt.show()
