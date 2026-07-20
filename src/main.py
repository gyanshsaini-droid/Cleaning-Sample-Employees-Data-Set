import pandas as pd

PATH = "/Users/gyanshsaini/SKILLS/Project/Pandas Projects/Employee Cleaning Dataset/data/data.csv"
OUTPUT_PATH = "/Users/gyanshsaini/SKILLS/Project/Pandas Projects/Employee Cleaning Dataset/cleaned_employees.csv"

df = pd.read_csv(PATH)
df = df.drop_duplicates()
df = df.dropna(subset=["Employee_ID"])
df[["City", "Department", "Email"]] = (
    df[["City", "Department", "Email"]].fillna("Missing")
)
df[['Age', 'Salary']] = (
    df[['Age', 'Salary']].fillna(0)
)

df.to_csv(OUTPUT_PATH, index=False)
print("Data cleaned successfully")