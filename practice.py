# The goal for a classification model would be to predict the 'species' 
# based on the four measurements (sepal_length, sepal_width, petal_length, petal_width).

import pandas as pd 

# Function to convert a TXT file to a CSV file
def txt_to_csv(input_txt_file, output_csv_file):
    df = pd.read_csv(input_txt_file)
    df.to_csv(output_csv_file, index=False)

# Function to print full information about the DataFrame
def print_full_info(df):
    # 1. Prints the DataFrame summary (including dtypes and non-null counts)
    print("--- 1. DataFrame Info (Types and Missing Values) ---")
    df.info() 
    
    print("\n---------------------------------------------------")
    
    # 2. Prints descriptive statistics for numerical columns
    print("--- 2. Descriptive Statistics for Numerical Columns ---")
    print(df.describe()) 

    print("\n---------------------------------------------------")

    # 3. Prints the first 5 rows for a visual inspection
    print("--- 3. Head (First 5 Rows) ---")
    print(df.head())

# Read the dataset
df = pd.read_csv("irisFlowerDataset.csv")

# Print full information about the DataFrame
print_full_info(df)

X = df[['sepal_length', 'sepal_width', 'petal_length', 'petal_width']]
y = df['species']