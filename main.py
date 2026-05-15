import pandas as pd
import matplotlib.pyplot as plt

# SECURITY INCIDENT DATA ANALYSIS PROJECT

# LOAD DATASET_*

df = pd.read_csv("data/Crime in Context.csv")

print("Dataset loaded successfully.\n")

# DISPLAY DATASET PREVIEW

print("FIRST FIVE ROWS OF DATASET")
print(df.head())

print("\n")

# DISPLAY DATASET INFORMATION

print("DATASET INFORMATION")
print(df.info())

print("\n")

# DISPLAY COLUMN NAMES

print("COLUMN NAMES")
print(df.columns)

print("\n")

# CHECK FOR MISSING VALUES

print("MISSING VALUES IN EACH COLUMN")
print(df.isnull().sum())

print("\n")

# REMOVE NATIONAL TOTALS
# The dataset contains rows labeled "United States".
# These are national totals and can distort city-level
# analysis, so they are removed.

filtered_df = df[
    df["agency_jurisdiction"] != "United States"
]

print("National totals removed successfully.\n")

# QUESTION 1
# WHICH JURISDICTIONS REPORTED THE HIGHEST NUMBER OF VIOLENT CRIMES?

print("QUESTION 1 ANALYSIS")
print("Top Jurisdictions by Violent Crimes\n")

top_crime_cities = filtered_df.sort_values(
    by="violent_crimes",
    ascending=False
)

top_10_cities = top_crime_cities[
    ["agency_jurisdiction", "violent_crimes"]
].head(10)

print(top_10_cities)

print("\n")

# QUESTION 2
# HOW HAVE VIOLENT CRIME RATES CHANGED OVER TIME?

print("QUESTION 2 ANALYSIS")
print("Average Violent Crimes Per Year\n")

crime_trends = df.groupby("report_year")[
    "violent_crimes"
].mean()

print(crime_trends)

print("\n")

# CALCULATE BASIC STATISTICS

print("BASIC STATISTICS FOR VIOLENT CRIMES\n")

average_crime = df["violent_crimes"].mean()
maximum_crime = df["violent_crimes"].max()
minimum_crime = df["violent_crimes"].min()

print(f"Average Violent Crimes: {average_crime}")
print(f"Maximum Violent Crimes: {maximum_crime}")
print(f"Minimum Violent Crimes: {minimum_crime}")

print("\n")

# FIND CITY WITH HIGHEST HOMICIDES

print("CITY WITH HIGHEST HOMICIDES\n")

highest_homicides = filtered_df.sort_values(
    by="homicides",
    ascending=False
)

print(
    highest_homicides[
        ["agency_jurisdiction", "homicides"]
    ].head(5)
)

print("\n")

# FIND CITY WITH HIGHEST ROBBERIES

print("CITY WITH HIGHEST ROBBERIES\n")

highest_robberies = filtered_df.sort_values(
    by="robberies",
    ascending=False
)

print(
    highest_robberies[
        ["agency_jurisdiction", "robberies"]
    ].head(5)
)

print("\n")

# GRAPH 1
# VIOLENT CRIME TREND OVER TIME

crime_trends.plot(kind="line")

plt.title("Average Violent Crimes Per Year")
plt.xlabel("Year")
plt.ylabel("Average Violent Crimes")

# Save graph image
plt.savefig("charts/violent_crime_trends.png")

plt.show()

print("\nThank you for reviewing this project.")