# Disease Predictor Project

## Overview
The Disease Predictor is a machine learning-based project designed to accurately predict the likelihood of various diseases based on user-provided health data. By utilizing advanced algorithms and datasets, the application provides users with insights and recommendations for health management.

## Features
- **Disease Prediction:** Predicts the probability of several diseases using user inputs.
- **User-Friendly Interface:** Intuitive design for ease of use.
- **Data Visualization:** Graphs and charts displaying prediction results.
- **Multi-Disease Support:** Capable of predicting multiple diseases based on a variety of parameters.

## Project Structure
```
/disease-predictor
│
├── /data  # Datasets used for training models
├── /models  # Model files and training scripts
├── /src  # Source code for the application
├── /notebooks  # Jupyter notebooks for data exploration
└── README.md  # Documentation for the project
```

## Installation Instructions
1. Clone the repository:
   ```bash
   git clone https://github.com/nitheyashri25/disease-predictor.git
   cd disease-predictor
   ```
2. Install the required libraries:
   ```bash
   pip install -r requirements.txt
   ```

## Usage Guide
1. Run the application:
   ```bash
   python src/app.py
   ```
2. Open your web browser and go to `http://localhost:5000` to access the application.
3. Enter the required health data and submit to receive predictions.

## Datasets
This project utilizes publicly available datasets for training and validation of the predictive models. The datasets include:
- Health metrics dataset
- Disease-specific datasets

## Model Information
The project employs several machine learning models such as:
- Logistic Regression
- Decision Trees
- Random Forests
- Support Vector Machines
These models are chosen based on their effectiveness in binary and multi-class classification tasks. Further details about model performance and accuracy can be found in the `/notebooks` directory.