def validate_data(df):

    if df.isnull().sum().sum() > 0:
        print("Validation Failed: Null Values Present")
        return False
    
    if (df['price'] <= 0).any():
        print("Validation Failed: Negative Value Found")
        return False
    
    print("Data Validation Passed\n")
    return True
    
