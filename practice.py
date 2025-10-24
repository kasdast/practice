# The goal for a classification model would be to predict the 'species' 
# based on the four measurements (sepal_length, sepal_width, petal_length, petal_width).

import pandas as pd 
import os
from sklearn.preprocessing import LabelEncoder

# Function to convert a TXT file to a CSV file
def txt_to_csv(inputTxt, outputCsv):
    if os.path.exists(outputCsv):
        print(f"CSV file '{outputCsv}' already exists. Skipping conversion.")
        return
    df = pd.read_csv(inputTxt)
    df.to_csv(outputCsv, index=False)
    print(f"Successfully converted '{inputTxt}' to '{outputCsv}'")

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

    # 3. Prints existing values as False and missing values as True
    print("--- 3. Empty Values ---")
    print(df.isna())

# Function to drop rows with missing values 
def drop_missing_values(dataFrame):
    dataFrame.dropna(inplace=True)

# Detects and converts categorical data to numerical using Label Encoding
def convert_categorical_data(df, column_name):
    # Initialize and fit LabelEncoder
    le = LabelEncoder()
    df[f"{column_name}_encoded"] = le.fit_transform(df[column_name])
    print(df)
    print("Category Mapping:", le.classes_)
    

# MAIN
input_txt_file = "irisFlowerDataset.txt"
output_csv_file = "irisFlowerDataset.csv"

# Convert TXT to CSV
txt_to_csv(input_txt_file, output_csv_file)

# Read the dataset
df = pd.read_csv(output_csv_file)

# Print full information about the DataFrame
print_full_info(df)

# Drop missing values
drop_missing_values(df)

print(df.dtypes)

convert_categorical_data(df, "species")

X = df[['sepal_length', 'sepal_width', 'petal_length', 'petal_width']]
y = df['species']