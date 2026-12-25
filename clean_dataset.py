import pandas as pd

# Display settings so tables print neatly on one line
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 1000)

# ---------------------------------------------------------
# 0. Load the original dataset (we will NEVER overwrite it)
# ---------------------------------------------------------
raw_file = "Unemployment in India.csv"
df = pd.read_csv(raw_file)
print("Original shape:", df.shape)

# ---------------------------------------------------------
# 1. Standardize column names
# ---------------------------------------------------------
# First remove extra spaces, then rename to clean snake_case names
df.columns = df.columns.str.strip()
df = df.rename(columns={
    "Region": "region",
    "Date": "date",
    "Frequency": "frequency",
    "Estimated Unemployment Rate (%)": "estimated_unemployment_rate_pct",
    "Estimated Employed": "estimated_employed",
    "Estimated Labour Participation Rate (%)": "estimated_labour_participation_rate_pct",
    "Area": "area",
})
print("\nStandardized column names:")
print(df.columns.tolist())

# ---------------------------------------------------------
# 2. Handle missing values
# ---------------------------------------------------------
all_null_rows = df.isnull().all(axis=1).sum()
partial_null_rows = (df.isnull().any(axis=1) & ~df.isnull().all(axis=1)).sum()
print(f"\nCompletely empty rows: {all_null_rows}")
print(f"Partially empty rows:  {partial_null_rows}")

# Remove ONLY rows where EVERY column is empty (no data is lost)
df = df.dropna(how="all").copy()
print("Shape after removing completely empty rows:", df.shape)

# ---------------------------------------------------------
# 3. Clean extra spaces inside text columns
# ---------------------------------------------------------
text_columns = ["region", "date", "frequency", "area"]
print("\nFrequency values BEFORE stripping spaces:")
print(df["frequency"].value_counts().to_dict())

for col in text_columns:
    df[col] = df[col].str.strip()

print("Frequency values AFTER stripping spaces:")
print(df["frequency"].value_counts().to_dict())

# ---------------------------------------------------------
# 4. Identify and remove duplicate records
# ---------------------------------------------------------
exact_duplicates = df.duplicated().sum()
key_duplicates = df.duplicated(subset=["region", "date", "area"]).sum()
print(f"\nExact duplicate rows (among real data): {exact_duplicates}")
print(f"Duplicate (region, date, area) records: {key_duplicates}")

# Safe to run even if count is 0, in case future data has duplicates
df = df.drop_duplicates()

# ---------------------------------------------------------
# 5. Convert date column into proper datetime format
# ---------------------------------------------------------
df["date"] = pd.to_datetime(df["date"], format="%d-%m-%Y", errors="coerce")
failed_dates = df["date"].isna().sum()
print(f"\nDates that failed to convert: {failed_dates}")
print(f"Date column data type: {df['date'].dtype}")
print(f"Date range: {df['date'].min().date()} to {df['date'].max().date()}")

# Convert estimated_employed from float (11999139.0) to integer (11999139)
# because every value is a whole number (number of people)
if (df["estimated_employed"] % 1 == 0).all():
    df["estimated_employed"] = df["estimated_employed"].astype("int64")

# Reset row index cleanly from 0 to 739 after dropping blank rows
df = df.reset_index(drop=True)

# ---------------------------------------------------------
# 6. Check numerical columns for incorrect / unusual values
# ---------------------------------------------------------
numeric_cols = [
    "estimated_unemployment_rate_pct",
    "estimated_employed",
    "estimated_labour_participation_rate_pct",
]
print("\nNumerical summary (min, max, mean, etc.):")
print(df[numeric_cols].describe().round(2))

u_rate = df["estimated_unemployment_rate_pct"]
lpr = df["estimated_labour_participation_rate_pct"]
employed = df["estimated_employed"]

print("\nValidation checks:")
print("  Unemployment rate < 0%:          ", (u_rate < 0).sum())
print("  Unemployment rate > 100%:        ", (u_rate > 100).sum())
print("  Unemployment rate == 0% (flag):  ", (u_rate == 0).sum())
print("  Unemployment rate > 50% (flag):  ", (u_rate > 50).sum())
print("  Employed <= 0:                   ", (employed <= 0).sum())
print("  Labour participation < 0%/> 100%:", ((lpr < 0) | (lpr > 100)).sum())

print("\nHigh unemployment rate rows (> 50%) - KEPT (COVID-19 lockdown period):")
print(df[u_rate > 50].sort_values("estimated_unemployment_rate_pct", ascending=False))

print("\nZero unemployment rate rows (== 0%) - KEPT (flagged as sampling limitation):")
print(df[u_rate == 0].sort_values(["region", "date"]))

# ---------------------------------------------------------
# 7. Final check & save cleaned dataset
# ---------------------------------------------------------
output_file = "unemployment_cleaned.csv"
df.to_csv(output_file, index=False)

print(f"\nSaved cleaned dataset to: {output_file}")
print("Final shape:", df.shape)
print("Remaining missing values:", df.isnull().sum().sum())
print("Remaining duplicates:", df.duplicated().sum())
print("\nFinal data types:")
print(df.dtypes)
print("\nFirst 5 rows of cleaned dataset:")
print(df.head())
