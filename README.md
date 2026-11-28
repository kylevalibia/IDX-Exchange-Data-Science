# IDX-Exchange-Data-Science

IDX Exchange Data Science Fall 2026 internship project. Predicting California property prices using a dataset with real transaction histories.

## Highlights
Here are the main takeaways from this project:
- Cleaned 14 months of data and performed basic exploratory data analysis to determine key factors that drive a home's evaluation.
- Progressed through a predictive model series, obtaining a final $R^2$ of **0.8874** using XGBoost and an MdAPE of **8.53%**.
- Presented [slide deck]() summarizing data, methods, models, and final evaluation.
- Created a web-app using Streamlit that takes user input and prints a predicted price along with a rough error range .
> The MdAPE obtained from the streamlit app is NOT the headlined researched MdAPE.
> Instructions to launch the app are at the bottom of the page.


## Overview
This project encompasses the work I have done during my time at IDX Exchange's 12-week internship program that spanned from September to December. The goal of this project was to **develop regression models for California property prices** based on real-world data obtained from the California Regional Multiple Listing Service (CRMLS).

### Preprocessing
The timeframes the data came from in this project spans from 2025/02 - 2026/04. After combining 14 months of datasets into one large dataset, preprocessing naturally comes after. This included imputing medians, removing strange outliers, and examining the overall data quality of the dataset. 

learned that one hot encoding city column was incredibly expensive yet granular



#### Train/Test Split
I used a chronological train/test split, where 2025/02 - 2026/02 was used as my training set, 2026/03 was my validation set, and 2026/04 was my test set. Naturally, all tuning was performed on the validation set and the test set was touched once at the end of my research.

### Models Used
The regression models used were in the order that follows:

#### Linear Regression
The first model was used to evaluate the very first feature set
hard to capture lat/lon

#### Decision Tree
The second model

#### Random Forest
The third model

#### XGBoost
The fourth model

### Results

The scores below are evaluated on the final dataset with all the final set features. For a full list of scores evaluated from previous iterations, see the file `metrics_summary.csv`.

#### Evaluation Metrics
| Model            | $R^2$    | MdAPE     | RMSE   | MAE     |
|------------------|----------|-----------|--------|---------|
| Linear Regression| 0.7904 | 12.72% | $438091.29 | $227364.22 |
| Decision Tree    | 0.8219 | 10.6%  | $403754.57 | $205603.37 |
| Random Forest    | 0.8725 | 8.34%  | $341737.84	| $166830.60 |
| XGBoost          | 0.8874 | 8.53%  | $321173.05 | $161964.12 |

## Instructions to Launch the App




