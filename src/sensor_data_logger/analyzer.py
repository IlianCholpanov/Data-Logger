import pandas as pd
import matplotlib.pyplot as plt

class Analyzer:
    def __init__(self, filename):
        self.filename = filename
        self.df = pd.read_csv(self.filename)

    def summary(self):
        print(self.df.groupby("sensor")["value"].describe())

    def plot(self, show=True):
        for sensor in self.df["sensor"].unique():
            data = self.df[self.df["sensor"] == sensor]
            plt.plot(pd.to_datetime(data["timestamp"]), data["value"], label=sensor)
        plt.xlabel("Time")
        plt.ylabel("value")
        plt.legend()
        if show:
            plt.show()

