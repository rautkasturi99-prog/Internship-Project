import runpy
from pathlib import Path

print("Welcome to CampusPulse!")

print("\nStarting Data Cleaning Process...")

project_folder = Path(__file__).resolve().parent

runpy.run_path(str(project_folder / "python" / "data_cleaning.py"))

print("\nCampusPulse Data Cleaning Completed Successfully!")