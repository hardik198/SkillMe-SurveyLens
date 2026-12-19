import pandas as pd



df = pd.read_csv("../Dataset/survey_results_public.csv", low_memory=False)



print("Dataset loaded successfully!")
print("Original dataset shape:", df.shape)

print("\nFirst 5 rows:")
print(df.head())

print("\nMissing values in the first 20 columns:")
print(df.isnull().sum().head(20))

print("\nColumn names:")
print(df.columns.tolist())

# Function to clean categorical columns

def clean_categories(df):

    cleaned_df = df.copy()

    categorical_columns = [
        'Country',
        'Employment',
        'EdLevel',
        'DevType'
    ]

    for column in categorical_columns:
        if column in cleaned_df.columns:

            cleaned_df[column] = cleaned_df[column].fillna("Unknown")

    return cleaned_df


# Apply the cleaning function

cleaned_df = clean_categories(df)



print("\nMissing values after categorical cleaning:")

for column in ['Country', 'Employment', 'EdLevel', 'DevType']:
    if column in cleaned_df.columns:
        print(column, ":", cleaned_df[column].isnull().sum())

print("\nCategorical cleaning completed successfully!")

# Feature Engineering: Create Experience Level

if 'WorkExp' in cleaned_df.columns:

    
    cleaned_df['WorkExp'] = pd.to_numeric(
        cleaned_df['WorkExp'],
        errors='coerce'
    )

    # Create experience categories

    cleaned_df['Experience_Level'] = pd.cut(
        cleaned_df['WorkExp'],
        bins=[-float('inf'), 2, 5, 10, float('inf')],
        labels=[
            'Beginner',
            'Junior',
            'Intermediate',
            'Experienced'
        ]
    )

    # Handle missing experience values

    cleaned_df['Experience_Level'] = (
        cleaned_df['Experience_Level']
        .cat.add_categories('Unknown')
        .fillna('Unknown')
    )

    print("\nExperience Level Distribution:")
    print(cleaned_df['Experience_Level'].value_counts())

    print("\nFeature engineering completed successfully!")

else:
    print("\nWorkExp column not found in dataset.")

    # Save the cleaned dataset

output_path = "survey_clean.csv"

cleaned_df.to_csv(output_path, index=False)

print("\nCleaned dataset saved successfully!")
print("File name:", output_path)
print("Final dataset shape:", cleaned_df.shape)



print("\n========== WEEK 2 FINAL REPORT ==========")

# Check dataset shape
print("\nCleaned Dataset Shape:")
print(cleaned_df.shape)

# Check missing values in categorical columns

print("\nMissing Values After Cleaning:")

categorical_columns = [
    'Country',
    'Employment',
    'EdLevel',
    'DevType'
]

for column in categorical_columns:
    if column in cleaned_df.columns:
        print(column, ":", cleaned_df[column].isnull().sum())

# Check new feature
print("\nExperience Level Summary:")
print(cleaned_df['Experience_Level'].value_counts())

# Check saved file
import os

if os.path.exists("survey_clean.csv"):
    print("\nSUCCESS: survey_clean.csv exists!")
else:
    print("\nERROR: Cleaned dataset not found!")

print("\n========== TASK COMPLETED ==========")