import pandas as pandasimport

#bring in the excel file.
original_excel_file = pandasimport.read_excel("weather_data.xlsx", na_values=["NA", "na", "N/A", "n/a"])

# any cells that are empty get changed to NaN.
cleaned_excel_file = original_excel_file.replace(r'^\s*$', pandasimport.NA, regex=True)

# if the column only has the title, delete the whole column
cleaned_excel_file = cleaned_excel_file.dropna(axis=1, how="all")

# 4. Fill empty cells based on column type:
#    - Numeric columns -> "null"
for col in cleaned_excel_file.columns:
    # Check if the column can be converted to numbers (ignoring empty cells)
    numeric_check = pandasimport.to_numeric(cleaned_excel_file[col], errors="coerce")
    if numeric_check.notna().any():
        cleaned_excel_file[col] = cleaned_excel_file[col].fillna("null")
    else:
        cleaned_excel_file[col] = cleaned_excel_file[col].fillna("no data")

# debug line for us
print(cleaned_excel_file.head())

#  and finally the csv file is made
cleaned_excel_file.to_csv("cleaned_weather_data.csv", index=False)

#let user see in shell that it happened
print("Saved successfully to cleaned_weather_data.csv")
