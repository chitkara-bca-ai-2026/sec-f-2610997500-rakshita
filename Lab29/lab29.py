import pandas as pd

df = pd.read_csv("campus_sales.csv")

print("----- STATISTICAL DATA ANALYSIS -----")

print("\n----- Dataset -----")
print(df)

print("\n----- Statistical Summary -----")

for col in ["Units_Sold", "Revenue"]:
    print(col, "-> Mean:", round(df[col].mean(), 2),
          "| Max:", df[col].max(),
          "| Min:", df[col].min())

column = input("\nSelect column (Units_Sold / Revenue): ")

if column in ["Units_Sold", "Revenue"]:

    print("\n----- Summary for", column, "-----")
    print("Mean Value:", round(df[column].mean(), 2))
    print("Maximum Value:", df[column].max())
    print("Minimum Value:", df[column].min())

    print("\n----- Record with Highest Value -----")
    print(df.loc[df[column].idxmax()])

    print("\n----- Record with Lowest Value -----")
    print(df.loc[df[column].idxmin()])

else:
    print("Invalid column!")