import pandas as pd
from sklearn.preprocessing import StandardScaler, LabelEncoder

def load_data(file_path):
    """Load data from CSV or database"""
    return pd.read_csv(file_path)

def clean_data(data):
    """Perform data cleaning steps like removing nulls, duplicates"""
    data = data.dropna()  # For simplicity, dropping rows with missing values
    return data

def feature_engineering(data):
    """Create new features or adjust existing ones"""
    # Example: Age from birthdate (assuming 'birthdate' is in YYYY-MM-DD format)
    data['age'] = 2022 - pd.to_datetime(data['birthdate']).dt.year
    return data

def preprocess_data(data):
    """Apply preprocessing steps like scaling and encoding"""
    scaler = StandardScaler()
    data_scaled = scaler.fit_transform(data.select_dtypes(include=[float, int]))
    
    encoder = LabelEncoder()
    for col in data.select_dtypes(include=[object]).columns:
        data[col] = encoder.fit_transform(data[col])
    
    return pd.DataFrame(data_scaled, columns=data.select_dtypes(include=[float, int]).columns)
