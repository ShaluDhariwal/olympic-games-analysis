# # preprocessor.py
# import pandas as pd
#
# def preprocess(df, region_df):
#     # Merge region data
#     df = df.merge(region_df, on='NOC', how='left')
#
#     # Drop duplicates (optional, but common cleanup step)
#     df.drop_duplicates(inplace=True)
#
#     # Add 'Games' column if not present
#     if 'Games' not in df.columns:
#         df['Games'] = df['Year'].astype(str) + ' ' + df['Season']
#
#     # Fill missing Medal entries with NaN (not empty strings)
#     df['Medal'].fillna(value=pd.NA, inplace=True)
#
#     # Convert column names to consistent format (optional)
#     df.columns = df.columns.str.strip()
#
#     return df


import pandas as pd

def preprocess(df, region_df):
    # 1. Standardize column names
    df.columns = df.columns.str.strip()
    region_df.columns = region_df.columns.str.strip()

    # 2. Force NOC columns to be strings and uppercase
    df['NOC'] = df['NOC'].astype(str).str.upper()
    region_df['NOC'] = region_df['NOC'].astype(str).str.upper()

    # 3. Merge region data
    # We use 'left' join so we don't lose rows, but we need 'region'
    df = df.merge(region_df, on='NOC', how='left')

    # 4. Fix for missing regions: if merge fails, use NOC as region
    df['region'] = df['region'].fillna(df['NOC'])

    # 5. Create 'Games' column
    df['Games'] = df['Year'].astype(str) + ' ' + df['Season']

    # 6. Clean Medals
    df['Medal'] = df['Medal'].replace('No medal', pd.NA)

    # 7. Drop duplicates
    df.drop_duplicates(inplace=True)

    return df