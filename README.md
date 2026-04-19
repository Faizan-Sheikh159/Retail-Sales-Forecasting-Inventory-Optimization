# 📦 Retail Sales Forecasting & Inventory Optimization System

## 🚀 Overview

This project is an end-to-end retail analytics system that forecasts future sales and generates inventory recommendations using historical retail data.

It converts raw transaction data into a proper **time-series dataset**, predicts future demand, and simulates inventory planning using business logic.

---

## 🎯 Problem Statement

Retail businesses face:

* ❌ Stockouts → losing sales
* ❌ Overstock → wasted capital

This system helps:

* predict future demand
* optimize stock levels
* generate reorder alerts

---

## 💼 Business Value

* Better demand planning
* Reduced inventory risk
* Smarter replenishment
* Data-driven decision making

---

## ⚙️ Tech Stack

* Python
* Pandas
* NumPy
* Matplotlib
* Scikit-learn
* Statsmodels
* Streamlit
* Plotly

---

## 🗂 Project Structure

```
Retail-Sales-Forecasting/
│
├── .streamlit/
│   └── config.toml
│
├── src/
│   ├── data_loader.py
│   ├── preprocessing.py
│   ├── eda.py
│   ├── feature_engineering.py
│   ├── model.py
│   ├── inventory.py
│   └── visualize.py
│
├── main.py
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 📊 How It Works

1. Load retail dataset
2. Clean & preprocess data
3. Convert to daily time series
4. Train forecasting model
5. Predict future sales
6. Simulate inventory
7. Generate reorder recommendations
8. Visualize using dashboard

---

## 📦 Installation

### Create Virtual Environment

```
python -m venv venv
venv\Scripts\activate
```

### Install Requirements

```
pip install -r requirements.txt
```

---

## ▶️ Run Project

### Step 1: Generate Data

```
python main.py
```

### Step 2: Launch Dashboard

```
streamlit run app.py
```

---

## 📈 Features

* Sales forecasting
* Inventory simulation
* Reorder alerts
* KPI dashboard
* Category & region analysis
* Interactive charts

---

## 📸 Screenshots


![Dashboard](images/dashboard.png)

![Forecast](images/forecast.png)

![Inventory](images/inventory.png)


---

## 🔮 Future Improvements

* Product-level forecasting
* Multi-store analysis
* Real-time dashboard
* Demand anomaly detection

---

## 🧠 Learning Outcomes

* Time-series transformation
* Forecasting models
* Inventory logic
* Dashboard development
* End-to-end project building

---

## 👨‍💻 Author

**Faizan Sheikh**

---

⭐ If you like this project, give it a star!
