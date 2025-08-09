# scripts/utils.py

import matplotlib.pyplot as plt
import seaborn as sns

def plot_line(data, x, y, title, xlabel, ylabel, hue=None):
    plt.figure(figsize=(12, 6))
    sns.lineplot(data=data, x=x, y=y, hue=hue)
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.grid(True)
    plt.tight_layout()
    plt.show()

def plot_bar(data, x, y, title, xlabel, ylabel, hue=None):
    plt.figure(figsize=(12, 6))
    sns.barplot(data=data, x=x, y=y, hue=hue)
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.grid(True)
    plt.tight_layout()
    plt.show()
