import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent
file_path = project_folder / "dataset" / "CampusPulse_Sample_Dataset.xlsx"

data = pd.read_excel(file_path)

print("Welcome to CampusPulse Data Cleaning!")

print("\nDataset Shape:")
print(data.shape)

print("\nColumn Names:")
print(data.columns.tolist())

print("\nFirst 5 Records:")
print(data.head())

print("\nMissing Values in Each Column:")
print(data.isnull().sum())
print("\nDuplicate Records:")
print(data.duplicated().sum())
print("\nData Types:")
print(data.dtypes)
print("\nUnique Enquiry IDs:")
print(data["EnquiryId"].nunique())
print("\nApplication Statistics:")
print(data["ReachedApplication"].value_counts())

print("\nAdmission Statistics:")
print(data["ReachedAdmission"].value_counts())

output_path = project_folder / "dataset" / "CampusPulse_Cleaned.csv"
data.to_csv(output_path, index=False)

print("\nCleaned dataset saved successfully!")
print(output_path)
