# Hyderabad_House-_Price-_Prediction
A beginner-friendly Machine Learning project that predicts house prices using Python. Compares Linear Regression, Decision Tree, and Random Forest algorithms, selects the best-performing model, and deploys it as an interactive Streamlit web application.


# 🏠 House Price Prediction Using Machine Learning

## 📌 Project Overview

This project focuses on predicting house prices using Machine Learning algorithms. It takes important property details such as area, number of bedrooms, bathrooms, property age, parking availability, and locality to estimate the house price.

The project implements and compares three Machine Learning regression algorithms to identify the best-performing model. The selected model is saved and integrated into an interactive web application using Streamlit.

## 🎯 Project Objectives

- Understand the complete Machine Learning workflow.
- Explore and preprocess a house price dataset.
- Train multiple regression algorithms.
- Compare model performance using evaluation metrics.
- Select the best-performing model.
- Save the trained model using Joblib.
- Deploy the prediction model using Streamlit.

## 🛠️ Technologies Used

- Python
- Pandas
- Matplotlib
- Scikit-learn
- Joblib
- Streamlit
- Google Colab
- GitHub

## 🤖 Machine Learning Algorithms

This project compares three regression algorithms:

1. Linear Regression
2. Decision Tree Regressor
3. Random Forest Regressor

The best model is selected based on the lowest Root Mean Squared Error (RMSE) on the test dataset.

## 📊 Model Evaluation Metrics

- **MAE:** Mean Absolute Error
- **RMSE:** Root Mean Squared Error
- **R² Score:** Coefficient of Determination

## 📂 Project Structure

```text
House-Price-Prediction/
│
├── app.py
├── house_price_model.pkl
├── requirements.txt
├── hyderabad_house_prices_dataset.csv
└── README.md
```

## ⚙️ How to Run the Project

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 3: Run the Streamlit Application

```bash
streamlit run app.py
```

### Step 4: Make Predictions

Enter the property details in the application and click the Predict House Price button to view the estimated price.

## 🌐 Deployment

The application is deployed using **Streamlit Community Cloud**.

Deployment platform: https://share.streamlit.io/

## 📌 Dataset Information

The project uses a synthetic Hyderabad house price dataset created for educational purposes.

The dataset includes:
- Area (square feet)
- Bedrooms
- Bathrooms
- Property age
- Parking availability
- Locality
- House price (in lakhs)

**Note:** The dataset contains generated sample values, not verified real estate transaction records. Predictions are intended for educational demonstration only.

## 🚀 Future Improvements

- Use verified real-world property datasets.
- Add more property-related features.
- Improve model performance through hyperparameter tuning.
- Compare additional regression algorithms.
- Develop a more advanced interactive dashboard.

## 👩‍💻 Learning Outcomes

Through this project, learners understand data preprocessing, regression algorithms, model evaluation, model selection, model saving, and deployment of Machine Learning applications.

---

**Project:** House Price Prediction Using Machine Learning

**Developed using:** Python, Scikit-learn and Streamlit.
