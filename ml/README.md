# 💧 Water Resource Management System (AI-Based)

An AI-driven web application that analyzes rainfall, groundwater, irrigation patterns, wind conditions, and dugwell dependency to assess water stress and sustainability in agricultural regions.

This project combines Machine Learning, Data Analytics, and a modern full-stack interface to support data-driven water resource planning.

---

## 🚀 Project Overview

Water scarcity is a growing challenge in agriculture. This system uses unsupervised machine learning to cluster regions based on hydrological and irrigation features and predict whether a region is **water-stressed** or **water-sustainable**.

The application allows users to input real-world parameters and instantly receive:
- Water stress classification
- Seasonal risk insights
- Comparative indicators
- Actionable recommendations

---

## 🧠 Machine Learning Approach

- **Algorithm**: K-Means Clustering (Unsupervised Learning)
- **Total Features Used**: 21 (derived from 7 user inputs)
- **Feature Scaling**: StandardScaler
- **Model Output**:
  - Cluster 0 → Water-Stressed Region
  - Cluster 1 → Water-Sustainable Region

The system intelligently expands user inputs into seasonal, groundwater, wind, and irrigation-based indicators internally.

---

## 📊 Dataset Information

- Government open datasets related to:
  - Rainfall distribution
  - Groundwater levels
  - Irrigated crop areas
- Preprocessing steps included:
  - Cleaning missing values
  - Feature aggregation
  - Seasonal rainfall modeling
  - Normalization and scaling

---

## 🖥️ Tech Stack

### Backend
- Python
- Flask
- Scikit-learn
- NumPy, Pandas
- Pickle (model persistence)

### Frontend
- HTML5
- Tailwind CSS
- JavaScript
- Glassmorphism UI
- Background video effects

### Machine Learning
- K-Means Clustering
- StandardScaler
- Unsupervised pattern discovery

---

## 🎯 Key Features

- AI-based water stress prediction
- Dynamic and transparent UI
- Seasonal risk breakdown
- What-if scenario simulation
- Visual 3D-style indicators
- Farmer-friendly insights

---

## ▶️ How to Run Locally

```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the app
python backend/app.py
