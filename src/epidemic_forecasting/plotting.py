import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd


def plot_cases(df) -> None:

    cols_to_plot = ["new_cases", "new_cases_smoothed"]

    sns.lineplot(data = df[cols_to_plot])
    plt.xlabel("Date")
    plt.ylabel("Cases")
    plt.xticks(rotation=45)

    plt.show()
