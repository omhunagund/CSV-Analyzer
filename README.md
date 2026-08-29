**CSV Analyzer**

A Python-based data analysis project designed to automatically load, explore, clean, and visualize CSV datasets using pandas, matplotlib, and seaborn. The provided scripts use the Titanic dataset as a practical example to demonstrate an automated exploratory data analysis (EDA) workflow.

**Features**

* **Data Profiling:** Automatically displays dataset previews, column data types, memory usage, and missing value counts.


* **Statistical Summaries:** Generates descriptive statistics for numerical columns and calculates value distributions for categorical data.


* **Data Cleaning:** Imputes missing numerical values (e.g., Age) using the median, fills missing categorical values (e.g., Embarked) using the mode, and removes duplicate records.


* **Filtering & Aggregation:** Demonstrates row filtering based on specific conditions (e.g., passengers with fares > 100) and groups data to calculate metrics like the average fare per passenger class.


* **Visualization:** Uses seaborn and matplotlib to plot density histograms (e.g., Age Distribution) and bar charts (e.g., Passenger Class Count).


* **Data Export:** Automatically saves the cleaned dataset as `titanic_cleaned.csv` and exports the descriptive statistics to `summary_stats.csv`.



**Requirements**

* Python 3.x
* `pandas`
* `matplotlib`
* `seaborn`

**Usage**

1. Install the required dependencies using `pip install pandas matplotlib seaborn`.

2. Place your target dataset (e.g., `titanic.csv`) in the specified directory and update the file path in the script.

3. Run the Python script or execute the cells within the Jupyter Notebook.

4. Review the console output for immediate data insights, observe the generated visualization windows, and retrieve the exported CSV files from your local directory for further use.