# plotter.py
import matplotlib.pyplot as plt

def plot_column(df, x_col, y_col):
    plt.figure(figsize=(8,4))
    plt.plot(df[x_col], df[y_col])
    plt.xlabel(x_col)
    plt.ylabel(y_col)
    plt.title(f"{y_col} vs {x_col}")
    plt.tight_layout()
    plt.show()
