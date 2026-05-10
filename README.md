# Car Price Prediction ML Project

Machine Learning project to predict used car prices using Python and Scikit-learn.

---

# Project Overview

This project predicts the selling price of used cars using Machine Learning techniques.  
The dataset was taken from Kaggle and analyzed using various data visualization techniques before training the model.

The complete workflow includes:

- Data Cleaning
- Exploratory Data Analysis (EDA)
- Data Visualization
- Train-Test Split
- One Hot Encoding
- Feature Scaling
- Column Transformer
- Pipeline Creation
- Linear Regression Model Training
- Model Saving using Pickle

---

# Project Structure

```bash
car-price-ml-project/
│
├── app.py
├── car_price_model.pkl
├── cardekho_dataset.csv
├── data_analysis.ipynb
├── model_training.ipynb
└── README.md
```

---

# Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn

---

# Data Analysis

Performed Exploratory Data Analysis (EDA) using:

- Heatmaps
- Scatter Plots
- Distribution Plots
- Correlation Analysis
- Price Comparison Graphs

These visualizations helped in understanding the relationship between features and car prices.

---

# Machine Learning Workflow

## 1. Data Preprocessing

Handled categorical and numerical data separately.

Applied:

- One Hot Encoding
- Feature Scaling

## 2. Column Transformer

Used `ColumnTransformer` to preprocess different column types efficiently.

## 3. Pipeline

Created a Scikit-learn Pipeline to combine:

- Preprocessing
- Scaling
- Linear Regression Model

## 4. Model Training

Used:

```python
LinearRegression()
```

for training the model.

---

# How to Run

## 1. Clone the Repository

```bash
git clone https://github.com/Vittalbhat7/car-price-ml-project.git
```

## 2. Install Requirements

```bash
pip install pandas numpy matplotlib seaborn scikit-learn
```

## 3. Run Jupyter Notebooks

Open:

- `data_analysis.ipynb`
- `model_training.ipynb`

## 4. Run the Application

```bash
python app.py
```

---

# Dataset Credit

Dataset taken from Kaggle:  
**CarDekho Used Car Dataset** by Manish Kumar.

---

# Author

**Vittal Bhat**  
BMS College of Engineering (BMSCE)

---
