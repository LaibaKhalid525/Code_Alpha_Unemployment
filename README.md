# Unemployment Analysis in India

This project analyzes unemployment trends in India using public data from Kaggle. It explores the effects of Covid-19, seasonal patterns, and state-wise trends to draw insights for policy recommendations.

## Structure

- `data/`: Raw CSV file from Kaggle
- `notebooks/`: Jupyter notebooks for each analysis phase
- `scripts/`: Reusable utility functions
- `outputs/`: Cleaned data and generated plots
- `reports/`: Final policy recommendations and visual reports
# 🇮🇳 Unemployment Analysis in India

This project analyzes unemployment data from India, focusing on the period during and around the COVID-19 pandemic. It explores trends, visualizes patterns, and provides insights for potential policy responses.

## 📁 Project Structure

```
Unemployment-Analysis/
│
├── data/                          # Contains raw dataset from Kaggle
├── notebooks/                     # Jupyter Notebooks for each analysis phase
├── outputs/                       # Cleaned data and generated visualizations
│   └── figures/                   # Plots and figures
├── reports/                       # Final analysis summary or presentation
├── scripts/                       # Utility functions for plotting etc.
├── README.md                      # Project documentation
└── requirements.txt               # Python package dependencies
```

## 🚀 Getting Started

1. Clone the repository or copy the file structure.
2. Download the dataset from [Kaggle](https://www.kaggle.com/datasets/gokulrajkmv/unemployment-in-india) and place it in the `data/` folder.
3. Install required libraries:

```bash
pip install -r requirements.txt
```

4. Run the notebooks in order from the `notebooks/` directory.

## 📊 Analysis Includes

- Data Cleaning and Preprocessing
- Urban vs Rural Unemployment Trends
- State-wise Unemployment Analysis
- Impact of COVID-19 on Unemployment
- Seasonal Trend Analysis
- Policy Recommendations

## 📈 Dataset

- Source: Kaggle - [Unemployment in India](https://www.kaggle.com/datasets/gokulrajkmv/unemployment-in-india)
## Setup

Install dependencies:
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("Unemployment in India.csv")

# Display first few rows
print(df.head())
