# 🌍 Global Seismic Trends Analysis

## 📌 Project Overview
This project analyzes global earthquake data to identify patterns in magnitude, depth, location, and time using data analytics techniques.

---

## 🎯 Objective
To analyze earthquake data and uncover insights related to:
- Magnitude distribution
- Depth levels
- Monthly trends
- Country-wise occurrences
- Geographic distribution

---

## 🛠️ Tools & Technologies Used
- Python (Pandas, NumPy, Requests)
- SQL (MySQL)
- Power BI

---

## 🔄 Project Workflow

### 1. Data Collection
- Data collected using USGS Earthquake API
- Data fetched month-by-month for better accuracy

### 2. Data Preprocessing (Python)
- Converted timestamps into readable format
- Handled missing values
- Created new features:
  - Month
  - Day of week
  - Depth category
  - Magnitude category
  - Country extraction

### 3. Database (SQL)
- Created MySQL database
- Loaded cleaned dataset into table
- Performed analysis using SQL queries

### 4. Data Visualization (Power BI)
Created an interactive dashboard with:
- Total Earthquakes (Card)
- Earthquakes by Month
- Earthquakes by Country
- Depth Category Distribution
- Magnitude Category Distribution
- Global Map Visualization

---

## 📊 Key Insights
- Most earthquakes are moderate in magnitude  
- Majority occur at shallow depths  
- Indonesia and Japan experience frequent earthquakes  
- No strong seasonal trend observed  
- Earthquakes are geographically concentrated  

---

## 🌍 Dashboard Preview
![Dashboard](screenshots/dashboard.png)
![Map](screenshots/map.png)
![Charts](screenshots/charts.png)

---

## 📁 Project Structure
global_seismic_trends_project/
│
├── dashboard/
│   └── earthquake_dashboard.pbix
│
├── notebook/
│   └── earthquake_analysis.ipynb
│
├── sql/
│   └── earthquake_queries.sql
│
├── screenshots/
│   ├── dashboard.png
│   ├── map.png
│   ├── charts.png
│
└── README.md

---

## 🚀 Conclusion
This project demonstrates an end-to-end data analytics workflow using Python, SQL, and Power BI to analyze global seismic activity.

---

## 💼 Resume Highlight
Built an end-to-end data analytics project analyzing global earthquake trends using Python, SQL, and Power BI, identifying key patterns in magnitude, depth, and geographic distribution.
