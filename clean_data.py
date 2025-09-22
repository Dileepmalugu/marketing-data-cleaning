import pandas as pd
import csv

# === Step 1: Auto-detect delimiter and load dataset ===
input_file = "marketing_campaign.csv"
output_file = "marketing_campaign_cleaned.csv"

print("Loading dataset...")

# Detect delimiter
with open(input_file, 'r', encoding='utf-8') as f:
    sample = f.read(2048)  # read a small sample
    dialect = csv.Sniffer().sniff(sample, delimiters=[',',';','\t','|'])
    delimiter = dialect.delimiter
    print(f"Detected delimiter: '{delimiter}'")

# Load using detected delimiter
df = pd.read_csv(input_file, delimiter=delimiter)

print("\n--- Dataset Info Before Cleaning ---")
print(df.info())
print(df.head())

# === Step 2: Handle missing values ===
print("\nHandling missing values...")
# Fill numerical nulls with median
for col in df.select_dtypes(include=['int64', 'float64']).columns:
    df[col].fillna(df[col].median(), inplace=True)

# Fill categorical nulls with mode
for col in df.select_dtypes(include=['object']).columns:
    if df[col].isnull().any():
        df[col].fillna(df[col].mode()[0], inplace=True)

# === Step 3: Remove duplicates ===
print("\nRemoving duplicates...")
df.drop_duplicates(inplace=True)

# === Step 4: Standardize text values (example: Gender column) ===
if 'Gender' in df.columns:
    df['Gender'] = (
        df['Gender']
        .astype(str)
        .str.strip()
        .str.lower()
        .replace({'m': 'male', 'f': 'female'})
    )

# === Step 5: Convert date columns ===
date_cols = [col for col in df.columns if 'date' in col.lower()]
for col in date_cols:
    df[col] = pd.to_datetime(df[col], errors='coerce')

# === Step 6: Clean column names ===
df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

# === Step 7: Fix data types (example: Age column) ===
if 'age' in df.columns:
    try:
        df['age'] = df['age'].astype(int)
    except:
        pass

# === Step 8: Save cleaned dataset ===
df.to_csv(output_file, index=False)

print("\n--- Cleaning Completed ---")
print(f"Cleaned dataset saved as: {output_file}")
print(df.info())
print(df.head())
