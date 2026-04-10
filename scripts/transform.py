import pandas as pd

def transform_data(df):
    
    df.columns = df.columns.str.strip()
    
    df =df.dropna() # Remove null Values

    df =df[df['price'] > 0] # Remove Negative Price

    df['total_Price'] = df['price'] * df['quantity'] # Create New Column

    df['order_date'] = pd.to_datetime(df['order_date']) # Convert Date Format

    print("Data Transformed Successfully\n")

    print(df) 

    return df