# ML-used-car-price-prediction-project
ML Used Car Selling Price Prediction Project

# 🚗 Used Car Price Prediction

## 📌 Project Overview

The **Used Car Price Prediction** project is a Machine Learning-based web application that estimates the selling price of a used car based on its specifications and other important features.

The main objective of this project is to build a predictive model that helps users estimate a reasonable resale price for a used car using historical car data.

The application is developed using Python, Scikit-learn, and Streamlit, providing an interactive and user-friendly interface for price prediction.

## 🎯 Objectives

- Analyze and understand used car pricing data.
- Perform data cleaning and exploratory data analysis (EDA).
- Handle missing values, duplicates, and inconsistent data.
- Apply feature engineering and categorical encoding.
- Build and compare multiple Machine Learning models.
- Improve model performance through hyperparameter tuning.
- Develop an interactive web application using Streamlit.
- Predict used car selling prices based on user inputs.

## 📊 Dataset

The dataset contains information about used cars, including:

- Brand
- Model
- Version
- Year
- Kilometers Driven
- Fuel Type
- Seller Type
- Transmission
- Owner Type
- Mileage
- Engine
- Maximum Power
- Torque
- Number of Seats
- Selling Price (Target Variable)

## ⚙️ Technologies & Libraries Used

- **Python** – Programming language
- **Pandas** – Data manipulation and analysis
- **NumPy** – Numerical computations
- **Matplotlib & Seaborn** – Data visualization
- **Scikit-learn** – Machine Learning and model evaluation
- **XGBoost** – Gradient boosting model
- **Joblib** – Saving and loading trained models
- **Streamlit** – Web application development
- **Git & GitHub** – Version control and project hosting

## 🔍 Project Workflow

### 1. Data Cleaning and Preprocessing
- Checked and handled missing values.
- Identified and removed duplicate records.
- Cleaned inconsistent values.
- Converted categorical and numerical data into suitable formats.

### 2. Exploratory Data Analysis (EDA)
- Analyzed numerical and categorical variables.
- Studied the relationship between car features and selling price.
- Used visualizations to identify trends and patterns.

### 3. Feature Engineering
Created additional features to improve prediction:

- **Car Age:** Calculated using the manufacturing year.
- **Kilometers Per Year:** Calculated using kilometers driven and car age.
- **Torque Conversion:** Converted torque values into a consistent Nm unit.
- Applied categorical encoding to Brand, Model, Version, and other categorical features.

### 4. Model Building

The following Machine Learning algorithms were explored:

- Linear Regression
- Ridge Regression
- Random Forest Regressor
- XGBoost Regressor

Hyperparameter tuning was performed to improve model performance.

### 5. Model Evaluation

Models were evaluated using:

- R² Score
- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- Mean Absolute Percentage Error (MAPE)

### 6. Final Model Selection

After hyperparameter tuning, the models achieved the following test results:

| Evaluation Metric | Random Forest | XGBoost |
|---|---:|---:|
| R² Score | 85.40% | 85.87% |
| MAE | ₹76,966.42 | ₹79,541.86 |
| RMSE | ₹2,17,624.74 | ₹2,14,105.23 |
| MAPE | 16.35% | 18.22% |

**Final Model: Tuned Random Forest Regressor**

Random Forest was selected because it achieved lower MAE and MAPE, indicating better average prediction accuracy in terms of these metrics.

A log transformation was applied to the target variable during model training, and predictions were converted back to the original price scale.

## 🌐 Streamlit Web Application

An interactive web application was developed using Streamlit.

### Application Features

- User-friendly interface.
- Car brand, model, and version selection.
- Input fields for car specifications.
- Dynamic dropdown selections.
- Used car selling price prediction.
- Predicted price displayed in Indian Rupees (₹).

## 📁 Project Structure

```text
ML-used-car-price-prediction-project/
│
├── App/
│   └── main.py
│
├── final_random_forest_model.joblib
├── encoding_maps.joblib
│
├── requirements.txt
├── README.md
└── LICENSE
```

## 🚀 How to Run the Project Locally

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
```

### Step 2: Navigate to the Project Folder

```bash
cd YOUR-REPOSITORY
```

### Step 3: Create a Virtual Environment (Optional)

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 4: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 5: Run the Streamlit Application

```bash
streamlit run App/main.py
```

The application will open in your browser at:

```text
http://localhost:8501
```

## 📈 Results

The final tuned Random Forest model achieved an R² score of approximately **85.40%** on the test dataset, with an MAE of approximately **₹76,966**.

The project demonstrates how Machine Learning can be applied to estimate used car resale prices and how a trained model can be integrated into an interactive web application.

## 🔮 Future Improvements

- Improve prediction accuracy with additional data.
- Explore advanced ensemble learning techniques.
- Add more vehicle specifications and market-related factors.
- Improve the user interface and user experience.
- Integrate real-time used car market data.
- Enhance model generalization on unseen car listings.

## 👩‍💻 Author

**[Your Name]**

Aspiring Data Analyst | Machine Learning Enthusiast

---

⭐ If you find this project interesting, feel free to explore the repository and share your feedback!
