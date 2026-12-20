import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


from epidemic_forecasting.prepare import load_cleaned_data
from epidemic_forecasting.plotting import plot_cases

def main():

    data = load_cleaned_data()
    plot_cases(data)


if __name__ == "__main__":
    main()
