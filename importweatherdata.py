import pandas as pandasimport

# 1. Load the original Excel file (it remains untouched)
original_excel_file = pandasimport.read_excel("weather_data.xlsx", na_values=["NA", "na", "N/A", "n/a"])

# 2. Convert whitespace-only cells to true missing values (NaN)
cleaned_excel_file = original_excel_file.replace(r'^\s*$', pandasimport.NA, regex=True)

# 3. Drop columns that are completely empty (only have a column title)
cleaned_excel_file = cleaned_excel_file.dropna(axis=1, how="all")

# 4. Fill empty cells based on column type:
#    - Numeric columns -> "null"
#    - Text/other columns -> "no data"
for col in cleaned_excel_file.columns:
    # Check if the column can be converted to numbers (ignoring empty cells)
    numeric_check = pandasimport.to_numeric(cleaned_excel_file[col], errors="coerce")
    if numeric_check.notna().any():
        cleaned_excel_file[col] = cleaned_excel_file[col].fillna("null")
    else:
        cleaned_excel_file[col] = cleaned_excel_file[col].fillna("no data")

# 5. Preview the result
print(cleaned_excel_file.head())

# 6. Export to a brand-new CSV file
cleaned_excel_file.to_csv("cleaned_weather_data.csv", index=False)
print("Saved successfully to cleaned_weather_data.csv")
