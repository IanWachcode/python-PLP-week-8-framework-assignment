import streamlit as st

st.title("CORD-19 Data Explorer")
st.write("Explore COVID-19 research metadata")

# Year filter
year_range = st.slider("Select year range", 2015, 2022, (2020, 2021))
filtered = df_clean[df_clean['year'].between(year_range[0], year_range[1])]

st.write(f"Showing {len(filtered)} papers")

# Show data sample
st.dataframe(filtered[['title', 'journal', 'year']].head())

# Visualizations
st.bar_chart(filtered['year'].value_counts().sort_index())
