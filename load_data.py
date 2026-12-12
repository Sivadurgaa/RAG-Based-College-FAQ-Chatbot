import pandas as pd

# Load the college FAQ dataset
df = pd.read_csv("data/college_faq.csv")

# Display the complete dataset
print("College FAQ Dataset:")
print(df)

# Display dataset information
print("\nDataset Information:")
print(df.info())

# Check for missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Remove duplicate records
df = df.drop_duplicates()

# Remove records with missing questions or answers
df = df.dropna(subset=["question", "answer"])

print("\nCleaned Dataset:")
print(df)

print("\nTotal FAQ Records:", len(df))
