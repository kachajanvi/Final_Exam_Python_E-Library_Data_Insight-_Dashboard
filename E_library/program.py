import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


class LibraryDashboard:

    def __init__(self):
        self.data = None


    # Load CSV
    def load_data(self, file_path):

        try:
            self.data = pd.read_csv(file_path)

            print("\nDataset Loaded Successfully!")

            print("\nMissing Values:")
            print(self.data.isnull().sum())

            print("\nDuplicate Rows:",
                  self.data.duplicated().sum())

        except:
            print("File not found!")



    # Statistics
    def calculate_statistics(self):

        if self.data is None:
            print("Load dataset first!")
            return


        print("\n========== Statistics ==========")


        print("Total Transactions:",
              len(self.data))


        print("Most Borrowed Book:",
              self.data["Book Title"].mode()[0])


        print("Average Duration:",
              round(np.mean(
              self.data["Borrowing Duration (Days)"]),2))


        print("Maximum Duration:",
              np.max(
              self.data["Borrowing Duration (Days)"]))


        print("Minimum Duration:",
              np.min(
              self.data["Borrowing Duration (Days)"]))


        print("Busiest Day:",
              self.data["Date"].mode()[0])



    # Filter
    def filter_transactions(self):

        if self.data is None:
            print("Load dataset first!")
            return


        genre = input("Enter Genre: ")


        result = self.data[
            self.data["Genre"] == genre
        ]


        print(result)



    # Report
    def generate_report(self):

        if self.data is None:
            print("Load dataset first!")
            return


        print("\n========== REPORT ==========")


        print("Total Transactions:",
              len(self.data))


        print("Most Borrowed Book:",
              self.data["Book Title"].mode()[0])


        print("Average Borrowing Duration:",
              round(np.mean(
              self.data["Borrowing Duration (Days)"]),2))


        print("============================")



    # Bar Chart
    def bar_chart(self):

        if self.data is None:
            print("Load dataset first!")
            return


        top = self.data[
            "Book Title"
        ].value_counts().head(5)


        plt.figure(figsize=(8,5))

        top.plot(kind="bar")


        plt.title("Top 5 Borrowed Books")

        plt.xlabel("Book")

        plt.ylabel("Count")


        plt.show()



    # Line Chart
    def line_chart(self):

        if self.data is None:
            print("Load dataset first!")
            return


        data = self.data.groupby("Date").size()


        plt.figure(figsize=(8,5))

        data.plot(marker="o")


        plt.title("Borrowing Trend")

        plt.xlabel("Date")

        plt.ylabel("Borrowings")


        plt.show()



    # Pie Chart
    def pie_chart(self):

        if self.data is None:
            print("Load dataset first!")
            return


        genre = self.data["Genre"].value_counts()


        plt.figure(figsize=(6,6))


        plt.pie(
            genre,
            labels=genre.index,
            autopct="%1.1f%%"
        )


        plt.title("Genre Distribution")


        plt.show()



    # Heatmap
    def heatmap(self):

        if self.data is None:
            print("Load dataset first!")
            return


        pivot = pd.pivot_table(
            self.data,
            index="Genre",
            columns="Book Title",
            values="Borrowing Duration (Days)",
            aggfunc="mean",
            fill_value=0
        )


        plt.figure(figsize=(10,6))


        sns.heatmap(
            pivot,
            annot=True
        )


        plt.title("Library Heatmap")


        plt.show()



dashboard = LibraryDashboard()


while True:


    print("\n====== E-Library Dashboard ======")

    print("1. Load CSV")

    print("2. Statistics")

    print("3. Filter by Genre")

    print("4. Generate Report")

    print("5. Bar Chart")

    print("6. Line Chart")

    print("7. Pie Chart")

    print("8. Heatmap")

    print("9. Exit")



    try:
        ch = int(input("Enter Choice: "))

    except:
        print("Enter number only")
        continue



    if ch == 1:

        path = input("Enter CSV File Name: ")

        dashboard.load_data(path)



    elif ch == 2:

        dashboard.calculate_statistics()



    elif ch == 3:

        dashboard.filter_transactions()



    elif ch == 4:

        dashboard.generate_report()



    elif ch == 5:

        dashboard.bar_chart()



    elif ch == 6:

        dashboard.line_chart()



    elif ch == 7:

        dashboard.pie_chart()



    elif ch == 8:

        dashboard.heatmap()



    elif ch == 9:

        print("Thank You!")

        break



    else:

        print("Invalid Choice")
