# 🏠 House Price Prediction Using Machine Learning

## 📌 Project Overview

The House Price Prediction project is a Machine Learning-based web application that predicts house prices based on different property features.

This project uses **Multiple Linear Regression (MLR)** to train a prediction model. The trained model is integrated with a Flask web application, where users can enter house details and get an estimated house price.

## 🎯 Project Objectives

- Understand and analyze house price dataset.
- Perform data preprocessing.
- Train a Multiple Linear Regression model.
- Test the trained model.
- Evaluate model performance using regression metrics.
- Save the trained model using Pickle.
- Build a web application using Flask.
- Deploy the project using GitHub and Render.

## 📊 Dataset Information

The dataset contains house-related information.

**Target Variable:**
- `price` – The price of the house.

**Input Features:**
1. Bedrooms
2. Bathrooms
3. Sqft Living
4. Sqft Lot
5. Floors
6. Waterfront
7. View
8. Condition
9. Sqft Above
10. Sqft Basement
11. Year Built
12. Year Renovated
13. City

The dataset contains 4,600 records and originally has 15 columns.

The constant `country` column was removed because it contains only one unique value.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Flask
- HTML
- CSS
- Pickle
- Google Colab
- PyCharm
- GitHub
- Render

## 🤖 Machine Learning Algorithm

**Multiple Linear Regression (MLR)**

Multiple Linear Regression is a supervised machine learning algorithm used to predict a continuous numerical value using multiple independent variables.

The model learns the relationship between house features and house prices.

## ⚙️ Project Workflow

1. Import the required Python libraries.
2. Load the house price dataset.
3. Explore and understand the dataset.
4. Perform data preprocessing.
5. Encode city names into numerical values.
6. Separate input features (X) and target variable (y).
7. Split the dataset into training and testing sets.
8. Train the Multiple Linear Regression model.
9. Predict house prices using the trained model.
10. Evaluate model performance.
11. Save the trained model as a `.pkl` file using Pickle.
12. Integrate the model with Flask.
13. Create the frontend using HTML and CSS.
14. Deploy the application using GitHub and Render.

## 📈 Model Evaluation

The model performance is evaluated using:

- R² Score
- Adjusted R² Score
- Root Mean Squared Error (RMSE)

These metrics help evaluate how well the model predicts house prices.

## 💾 Model Saving

The trained machine learning model is saved as:

`MLR_MODEL.pkl`

Pickle is used to save and load the trained model.

## 🌐 Web Application

The Flask web application allows users to enter house details through a webpage.

**How it works:**

1. Open the web application.
2. Enter the required house details.
3. Submit the input values.
4. The Flask backend sends the values to the trained model.
5. The model predicts the estimated house price.
6. The predicted price is displayed on the webpage.

## 📁 Project Structure

```text
House_Price_Prediction/
│
├── app.py
├── MLR_MODEL.pkl
├── requirements.txt
├── Procfile
├── README.md
│
└── templates/
    └── index.html
```

## ▶️ How to Run the Project Locally

**Step 1: Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_LINK
```

**Step 2: Open the project folder**

```bash
cd House_Price_Prediction
```

**Step 3: Install the required libraries**

```bash
pip install -r requirements.txt
```

**Step 4: Run the Flask application**

```bash
python app.py
```

**Step 5: Open the application**

Open this URL in your browser:

```text
http://127.0.0.1:5000/
```

## 🚀 Deployment

The project can be deployed using **Render**.

Deployment steps:

1. Upload the project files to GitHub.
2. Connect the GitHub repository to Render.
3. Create a new Web Service.
4. Configure the build and start commands.
5. Deploy the application.
6. Access the application using the public Render URL.

## 📚 Learning Outcomes

Through this project, I learned:

- Basics of Machine Learning.
- Data preprocessing and feature encoding.
- Training and testing a regression model.
- Multiple Linear Regression.
- Model evaluation techniques.
- Saving and loading ML models using Pickle.
- Connecting a machine learning model with Flask.
- Creating a simple web frontend using HTML and CSS.
- Deploying a Python web application.

## 👨‍💻 Author

**House Price Prediction Project**

Developed as a Machine Learning project to understand regression algorithms and real-world model deployment.

---

⭐ If you find this project useful, feel free to explore the repository!