import pandas as pd
import os

def process_data(file_path: str):
    df = pd.read_csv(file_path)

    # Example cleaning
    df = df.dropna(subset=['name'])  # remove rows with missing name
    df['age'] = df['age'].fillna(df['age'].mean())

    file_name = os.path.basename(file_path)
    output_path = os.path.join("data", f"processed_{file_name}")

    df.to_csv(output_path, index=False)

    return df


def transform_data(df, column, operation):
    if operation == "drop":
        df = df.drop(columns=[column])
    elif operation == "fillna":
        df[column] = df[column].fillna("Unknown")

    return df