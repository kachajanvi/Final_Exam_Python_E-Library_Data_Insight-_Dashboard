import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

class LibraryDashboard:
    def __init__(self):
        self.df = None

    def load_data(self):
        try:
            self.df = pd.read_csv("library_transactions.csv")
            print("Data Loaded Successfully!\n")
            print(self.df.head())
        except Exception as e:
            print("Error:", e)

    def dataset_info(self):
        if self.df is None:
            print("Data not loaded!")
            return
        
        print("\n========== DATASET INFO ==========")
        print(self.df.info())

    def dataset_summary(self):
        if self.df is None:
            print("Data not Loaded!")
            return

        print("\n========== SUMMARY ==========")
        print(self.df.describe())

    def numpy_analysis(self):
        print("\n========== NUMPY ANALYSIS ==========")

        duration = np.array(self.df["Borrowing Duration (Days)"])

        print("Average Duration :", np.mean(duration))
        print("Maximum Duration :", np.max(duration))
        print("Minimum Duration :", np.min(duration))
        print("Total Duration :", np.sum(duration))

    def genre_analysis(self):
        if self.df is None or self.df.empty:
            print("Data not Loaded!")
            return

        print("\n========== GENRE COUNT ==========")
        print(self.df["Genre"].value_counts())

    def bar_chart(self):
        plt.figure(figsize=(8,5))
        self.df["Genre"].value_counts().plot(kind="bar", color="skyblue")
        plt.title("Books by Genre")
        plt.xlabel("Genre")
        plt.ylabel("Count")
        plt.show()

    def line_graph(self):
        monthly = self.df.groupby("Date")["Borrowing Duration (Days)"].mean()

        plt.figure(figsize=(8,5))
        monthly.plot(marker='o')
        plt.title("Borrowing Duration")
        plt.xlabel("Date")
        plt.ylabel("Average Days")
        plt.show()

    def pie_chart(self):
        self.df["Genre"].value_counts().plot(
            kind="pie",
            autopct="%1.1f%%",
            figsize=(6,6)
        )
        plt.title("Genre Distribution")
        plt.ylabel("")
        plt.show()

    def heatmap(self):
        plt.figure(figsize=(6,4))
        sns.heatmap(
            self.df[["Borrowing Duration (Days)"]].corr(),
            annot=True,
            cmap="coolwarm"
        )
        plt.title("Heatmap")
        plt.show()


obj = LibraryDashboard()

obj.load_data()
obj.dataset_info()
obj.dataset_summary()
obj.numpy_analysis()
obj.genre_analysis()
obj.bar_chart()
obj.line_graph()
obj.pie_chart()
obj.heatmap()
