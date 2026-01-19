#helper.py
import numpy as np
import pandas as pd


def fetch_medal_tally(df, year, country):
    # Ensure all required columns exist before dropping duplicates
    cols_to_check = ['Team', 'NOC', 'Games', 'Year', 'City', 'Sport', 'Event', 'Medal']

    # Filter only those columns that actually exist in df to prevent KeyError
    available_cols = [c for c in cols_to_check if c in df.columns]

    medal_df = df.drop_duplicates(subset=available_cols)
    if year == 'Overall' and country == 'Overall':
        temp_df = medal_df
    elif year == 'Overall' and country != 'Overall':
        temp_df = medal_df[medal_df['region'] == country]
    elif year != 'Overall' and country == 'Overall':
        temp_df = medal_df[medal_df['Year'] == int(year)]
    else:
        temp_df = medal_df[(medal_df['Year'] == int(year)) & (medal_df['region'] == country)]

    # Create medal counts pivot
    if year == 'Overall' and country != 'Overall':
        medal_counts = temp_df.groupby(['Year', 'Medal']).size().unstack(fill_value=0)
        for medal in ['Gold', 'Silver', 'Bronze']:
            if medal not in medal_counts.columns:
                medal_counts[medal] = 0
        medal_counts = medal_counts[['Gold', 'Silver', 'Bronze']]
        medal_counts['Total'] = medal_counts.sum(axis=1)
        medal_counts = medal_counts.sort_index().reset_index()
        return medal_counts

    else:
        medal_counts = temp_df.groupby('region')['Medal'].value_counts().unstack(fill_value=0)
        for medal in ['Gold', 'Silver', 'Bronze']:
            if medal not in medal_counts.columns:
                medal_counts[medal] = 0
        medal_counts = medal_counts[['Gold', 'Silver', 'Bronze']]
        medal_counts['Total'] = medal_counts.sum(axis=1)
        medal_counts = medal_counts.sort_values(by=['Gold', 'Silver', 'Bronze'], ascending=False).reset_index()
        return medal_counts


def country_year_list(df):
    years = df['Year'].dropna().unique().tolist()
    years.sort()
    years.insert(0, 'Overall')

    # Ensure 'region' column exists before trying to pull values
    if 'region' in df.columns:
        countries = np.unique(df['region'].dropna().values).tolist()
    else:
        # Fallback to NOC if region is missing
        countries = np.unique(df['NOC'].dropna().values).tolist()

    countries.sort()
    countries.insert(0, 'Overall')

    return years, countries


def data_over_time(df, col):
    temp_df = df.drop_duplicates(['Year', col])
    nations_over_time = temp_df.groupby('Year').size().reset_index(name=col)
    nations_over_time = nations_over_time.sort_values('Year')
    nations_over_time.rename(columns={'Year': 'Edition'}, inplace=True)
    return nations_over_time


def most_successful(df, sport):
    temp_df = df.dropna(subset=['Medal'])
    if sport != 'Overall':
        temp_df = temp_df[temp_df['Sport'] == sport]

    x = temp_df['Name'].value_counts().reset_index().head(15)
    x.columns = ['Name', 'Medals']
    merged_df = x.merge(df, on='Name', how='left')[['Name', 'Medals', 'Sport', 'region']].drop_duplicates('Name')

    return merged_df


def yearwise_medal_tally(df, country):
    temp_df = df.dropna(subset=['Medal'])
    temp_df = temp_df.drop_duplicates(subset=['Team', 'NOC', 'Games', 'Year', 'City', 'Sport', 'Event', 'Medal'])
    country_df = temp_df[temp_df['region'] == country]
    final_df = country_df.groupby('Year')['Medal'].count().reset_index()

    return final_df


def country_event_heatmap(df, country):
    temp_df = df.dropna(subset=['Medal'])
    temp_df = temp_df.drop_duplicates(subset=['Team', 'NOC', 'Games', 'Year', 'City', 'Sport', 'Event', 'Medal'])
    country_df = temp_df[temp_df['region'] == country]
    heatmap_df = country_df.pivot_table(index='Year', columns='Sport', values='Medal', aggfunc='count').fillna(0)

    return heatmap_df


def most_successful_countrywise(df, country):
    temp_df = df.dropna(subset=['Medal'])
    temp_df = temp_df[temp_df['region'] == country]
    top_athletes = temp_df['Name'].value_counts().reset_index().head(15)
    top_athletes.columns = ['Name', 'Medals']
    merged_df = top_athletes.merge(df, on='Name', how='left')[['Name', 'Medals', 'Sport', 'region']].drop_duplicates('Name')

    return merged_df



