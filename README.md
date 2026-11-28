# IDX-Exchange-Data-Science

IDX Exchange Data Science Fall 2026 internship project. Predicting California property prices using a dataset with real transaction histories.

## Highlights
Here are the main takeaways from this project:
- Cleaned 14 months of data and performed basic exploratory data analysis to determine key factors that drive a home's evaluation.
- Progressed through a predictive model series, obtaining a final $R^2$ of **0.8874** using XGBoost and an MdAPE of **8.53%**.
- Present slide deck summarizing data, methods, models, and final evaluation.
- Created a web-app using Streamlit that takes user input and prints a predicted price along with a rough error range .
> The MdAPE obtained from the Streamlit app is NOT the headlined researched MdAPE. Instructions to launch the app are at the bottom of the page.


## Overview
This project encompasses the work I have done during my time at IDX Exchange's 12-week internship program that spanned from September to December. The goal of this project was to **develop regression models for California property prices** based on real-world data obtained from the California Regional Multiple Listing Service (CRMLS). The data set consists of 14 months of real transactional history spanning from 2025/02 - 2026/04.

### Preprocessing
After combining 14 months of datasets into one large dataset, preprocessing naturally comes after. This included imputing medians, removing strange outliers, and examining the overall data quality of the dataset.

The following data entries were removed:
- Entries with 0 `LivingArea` and 0 `Bathrooms`. Many of the entries with one column of 0 had many other values with 0.
- Entries with a `ClosePrice > 1000` and `LivingArea > 150`.
- Entries with a `CloseDate` preceding a `ListingContractDate`.
The amount of entries removed was about 1.207% of the total dataset

#### Train/Test Split
I used a chronological train/test split, where 2025/02 - 2026/02 was used as my training set, 2026/03 was my validation set, and 2026/04 was my test set. Naturally, all tuning was performed on the validation set and the test set was touched once at the end of my research.

Using the training set, I calculated the 0.5th percentile and 99.5th percentile of the `ClosePrice` and removed entries outside of this boundary. The column `LotSizeSquareFeet` contained a sizable chunk of entries with missing columns. With that, I imputed the medians first on the city level then on the global level as a fallback using the training set's data. The rest of the missing data was removed. All removed entries amounted to about 1.16% of the training data.

The same process is applied to the test/validation sets using the training set's medians/percentiles. This amounted to about 1.783% removed.


### Feature Engineering

The first engineered feature involved creating a new column `CityPriceLevel`. Instead of one hot encoding every city (which is what I did originally), I calculated a scale at which the lower priced cities receive a lower number while higher priced cities receive a higher number. With this, I added columns multiplying this number with the living area and lot size. 

Some other engineered features included the property's age at sale, bed/bath ratio, multiplying $Lat^2$ and $Lon^2$, and creating a geographic school district layer that works similarly with the city price level. 


### Models Used
The regression models used were in the order that follows:

#### Linear Regression
The first model was used to evaluate the very first feature set. Capturing location features such as latitude and longitude is difficult with this model.

#### Decision Tree
Better captured the relationship between location and price, resulting in a much higher $R^2$.
Parameters tested and tuned:
- Depth
- Leaf

#### Random Forest
Random Forest performed the best of the prior two, but struggled with a long run time when fitting.
Parameters tested and tuned:
- Depth
- Leaf

#### XGBoost
The fourth model
Parameters tested and tuned:
- Depth
- Learning Rate
- n_estimators

### Results

The scores below are evaluated on the final dataset with all the final set features. For a full list of scores evaluated from previous iterations, see the file `metrics_summary.csv`.

#### Evaluation Metrics
| Model            | $R^2$    | MdAPE     | RMSE   | MAE     |
|------------------|----------|-----------|--------|---------|
| Linear Regression| 0.7904 | 12.72% | $438091.29 | $227364.22 |
| Decision Tree    | 0.8219 | 10.6%  | $403754.57 | $205603.37 |
| Random Forest    | 0.8725 | 8.34%  | $341737.84	| $166830.60 |
| XGBoost          | 0.8874 | 8.53%  | $321173.05 | $161964.12 |

#### MdAPE Across Price Bands

Random Forest and XGBoost both perform similarly and better than the other two models.

![MdAPE](https://github.com/kylevalibia/IDX-Exchange-Data-Science/blob/main/streamlitapp/MdAPE%20model%20comparison.png)


## Instructions to Launch the App

Ensure Python version [3.11 to 3.15](https://www.python.org/downloads/) is installed on your device.

Download [app.py](../blob/main/app.py) and [streamlitmodel.joblib](blob/main/streamlitmodel.joblib)

Type in your terminal:
```
python -m venv .venv
```
Activate your virtual environment.
```
# Windows command prompt
.venv\Scripts\activate.bat

# Windows PowerShell
.venv\Scripts\Activate.ps1

# macOS and Linux
source .venv/bin/activate
```
Install Streamlit.
```
pip install streamlit
```
Run the Streamlit app.
```
streamlit run app.py
```
