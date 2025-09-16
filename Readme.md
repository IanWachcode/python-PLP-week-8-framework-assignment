# CORD-19 Data Exploration Project

## Overview

This project explores the **CORD-19 metadata.csv** dataset, which contains metadata of COVID-19 research papers. The workflow follows a standard **data science pipeline**:

1. **Data Loading & Exploration**
2. **Data Cleaning & Preparation**
3. **Analysis & Visualization**
4. **Streamlit Application**
5. **Documentation & Reflection**

## Requirements

Install the required libraries before running the notebook:

```bash
pip install pandas matplotlib wordcloud streamlit
```

## Files

* **cord19\_analysis.ipynb** → Main Jupyter Notebook with all steps.
* **app.py** → Streamlit app for interactive exploration.
* **metadata.csv** → Input dataset (downloaded from CORD-19).

## How to Run

### Jupyter Notebook

1. Open the notebook:

   ```bash
   jupyter notebook cord19_analysis.ipynb
   ```
2. Run all cells step by step.

### Streamlit App

1. Save the Streamlit section of the notebook as `app.py`.
2. Run the app:

   ```bash
   streamlit run app.py
   ```
3. Explore the interactive dashboard in your browser.

## Expected Outcomes

By completing this project, you will:

* Understand the structure and size of the dataset.
* Identify missing data and perform basic cleaning.
* Generate insights such as publication trends and top journals.
* Visualize common words in research titles using a word cloud.
* Interactively explore the dataset with Streamlit.

## Reflection

* **Challenges:** Handling missing values, managing large datasets.
* **Learning:** Data cleaning and feature engineering are critical before analysis. Visualization provides quick insights. Streamlit makes sharing results straightforward.

## License

This project is for educational purposes only. Data is sourced from the **CORD-19 dataset**.
