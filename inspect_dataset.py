# Step 1: Import the pandas library and give it the short nickname "pd"
import pandas as pd

# Optional display settings so all columns show neatly on one line
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 1000)

# Step 2: Load the CSV dataset into a table called "df" (DataFrame)
file_path = "Unemployment in India.csv"
df = pd.read_csv(file_path)

# Step 3: Display the first 10 rows
print("=== First 10 Rows ===")
print(df.head(10))

# Step 4: Display the number of rows and columns
print("\n=== Shape (Rows, Columns) ===")
print(df.shape)
print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")

# Step 5: Display all column names (as a list so extra spaces are visible)
print("\n=== Column Names ===")
print(df.columns.tolist())

# Step 6: Display the data type of each column
print("\n=== Data Types ===")
print(df.dtypes)

# Step 7: Check for missing (empty/NaN) values in each column
print("\n=== Missing Values per Column ===")
print(df.isnull().sum())

# Count rows where ALL columns are empty
print("\nCompletely empty rows:", df.isnull().all(axis=1).sum())

# Step 8: Check for duplicate records
print("\n=== Duplicate Records ===")
print("Total duplicate rows (including empty rows):", df.duplicated().sum())
print("Duplicate rows among actual data rows:", df.dropna(how="all").duplicated().sum())
