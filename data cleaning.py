# Convert publish_time to datetime
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')

# Extract year
df['year'] = df['publish_time'].dt.year

# Abstract word count
df['abstract_word_count'] = df['abstract'].fillna("").apply(lambda x: len(x.split()))

# Drop columns with too many missing values (>90%)
missing_percent = df.isnull().mean() * 100
drop_cols = missing_percent[missing_percent > 90].index
df_clean = df.drop(columns=drop_cols)
