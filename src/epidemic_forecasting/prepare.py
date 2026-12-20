import pandas as pd

from pathlib import Path



PROJECT_ROOT = Path(__file__).resolve().parents[2]

def clean_data() -> pd.DataFrame:

    DATA_PATH = PROJECT_ROOT/ "data" / "raw_data.csv"
    # Read data
    raw_data  = pd.read_csv(DATA_PATH)

    # Filter columns
    cols = [
        'date',
        'new_cases',
        'new_cases_smoothed',
        'new_deaths',
        'new_deaths_smoothed',
        'population',
    ]

    # Filter dates
    start_date = '2021-05-01'
    end_date = '2022-05-31'

    data = raw_data.loc[raw_data['location'] == 'United Kingdom', cols].copy()
    data['date'] = pd.to_datetime(data['date'])
    data = data.loc[data['date'].between(start_date, end_date)]

    # Remove revisions and NaN values
    num_cols = cols[1:]
    data = data.dropna(subset=num_cols)
    data = data.loc[(data[num_cols] >= 0).all(axis=1)]

    # Set date as index
    data = data.set_index('date')
    
    return data


def load_cleaned_data() -> pd.DataFrame:

    return clean_data()

# Export cleaned data
#CLEANED_PATH = DATA_PATH.with_name("cleaned_data.csv")
#data.to_csv(CLEANED_PATH, index = True)
