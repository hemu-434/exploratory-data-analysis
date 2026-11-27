# Exploratory Data Analysis Using Python

Portfolio project using a synthetic sales dataset.

## Workflow
- Inspect data types, missing values and duplicates.
- Clean dates, numeric values and duplicate records.
- Calculate descriptive statistics and regional sales totals.
- Visualize trends, distributions and relationships with Matplotlib and Seaborn.

## Run
```bash
pip install -r requirements.txt
python src/eda.py
```

Outputs: cleaned CSV and chart PNG in `outputs/`.

## Dataset
Date, region, product, sales and units. All records are synthetic.
The script imputes missing sales with the median; document this assumption when interpreting results.

## Resume bullets
- Cleaned synthetic sales data using Pandas and NumPy, handling missing values and duplicates.
- Conducted descriptive and grouped analysis to explore sales patterns.
- Created trend, distribution and relationship visualizations using Matplotlib and Seaborn.
