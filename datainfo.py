import pandas as pd

def load_csv(file_path):
   
    d = pd.read_csv(file_path)
    return  d

def get_shape(df):
    

    return df.shape

def get_column_names(df):
   
    return df.columns.tolist()

def get_data_types(df):
    
    return df.dtypes

def get_missing_values(df):
   
    return df.isnull().sum()

def get_summary(df):
    
    return df.describe()

if __name__ == '__main__':
    file_path = 'model\loan_approval_dataset.csv'
    df = load_csv(file_path)

    print("Shape of the dataset:")
    print(get_shape(df))

    print("\nColumn names:")
    print(get_column_names(df))

    print("\nData types:")
    print(get_data_types(df))

    print("\nMissing values:")
    print(get_missing_values(df))

    print("\nSummary statistics:")
    print(get_summary(df))


