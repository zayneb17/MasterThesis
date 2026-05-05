import matplotlib.pyplot as plt

def set_style():
    plt.rcParams.update({
        "figure.figsize": (6, 4),
        "font.size": 12,
        "axes.labelsize": 12,
        "axes.titlesize": 13,
        "legend.fontsize": 10,
        "xtick.direction": "in",
        "ytick.direction": "in",
        "xtick.top": True,
        "ytick.right": True,
    })