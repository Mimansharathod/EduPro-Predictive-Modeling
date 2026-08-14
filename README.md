# EduPro Predictive Modeling for Course Demand and Revenue Forecasting

## Project Overview

This project uses Machine Learning to analyze EduPro online course data and predict:

* Future Course Enrollment Demand
* Future Course Revenue

The objective is to help the online learning platform make data-driven decisions related to course planning, pricing, revenue forecasting, and prioritization of high-potential courses.

## Dataset

The dataset contains information about 60 online courses, including course category, type, level, instructor-related features, pricing, ratings, duration, historical enrollments, and revenue.

**Dataset File:** `EduPro Online Platform.xlsx`

## Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Scikit-learn
* Jupyter Notebook

## Machine Learning Models

### 1. Future Enrollment Demand Prediction

Different machine learning models were evaluated to predict future course enrollments.

**Best Model:** Tuned Random Forest

**Performance:**

* MAE: 5.63
* RMSE: 7.18
* R² Score: -0.1848

The negative R² score indicates limited predictive signal in the available enrollment dataset, so these predictions should be interpreted with caution.

### 2. Future Revenue Prediction

A machine learning model was developed to predict future revenue for paid courses.

**Best Model:** Tuned Gradient Boosting

**Performance:**

* MAE: ₹1,545.91
* RMSE: ₹1,861.44
* R² Score: 0.9207

The revenue model demonstrated strong predictive performance.

## Key Insights

* Course duration and course rating were important factors influencing future enrollment demand.
* Historical enrollments also contributed to demand prediction.
* Course price and historical revenue were the strongest drivers of future revenue.
* The courses with high predicted future revenue included:

  * Python Basics
  * Business Strategy
  * Computer Vision
  * Data Encryption
  * Deep Learning

## Business Recommendations

* Prioritize courses with high predicted revenue potential.
* Monitor course duration and ratings to support demand planning.
* Use historical course performance for future enrollment and revenue forecasting.
* Optimize pricing decisions using predicted revenue insights.
* Focus marketing and resource allocation on high-potential courses.

## Limitations

* The dataset contains only 60 courses.
* The enrollment demand model achieved a negative R² score, indicating limited predictive accuracy.
* The revenue model was trained using only 22 paid courses.
* Important factors such as marketing spend, learner demographics, instructor popularity, reviews, and seasonal trends were not available.

## Future Scope

* Use a larger dataset covering multiple years.
* Include learner engagement, marketing campaigns, completion rates, reviews, and seasonal factors.
* Collect more historical enrollment data to improve demand prediction.
* Test additional machine learning models and advanced hyperparameter tuning.
* Develop a real-time prediction system.
* Create an interactive Power BI or Tableau dashboard.

## Project Files

* `EduPro_Predictive_Modeling.ipynb` - Complete Jupyter Notebook containing data analysis, preprocessing, machine learning models, evaluation, visualizations, and business insights.
* `EduPro Online Platform.xlsx` - Dataset used for the project.

## Author

**Mimansha Rathod**

Unified Mentor Internship Project

