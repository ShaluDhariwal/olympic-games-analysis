#app.py
import streamlit as st
import pandas as pd
import preprocessor
import helper
import plotly.express as px
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.figure_factory as ff

# Load data
df = pd.read_csv('olympics_dataset.csv')
region_df = pd.read_csv('noc_regions.csv')

# Preprocess data
df = preprocessor.preprocess(df, region_df)

# UI Elements
st.markdown(
    "<div style='text-align: center;'>"
    "<img src='https://upload.wikimedia.org/wikipedia/commons/5/5c/Olympic_rings_without_rims.svg' width='120'/>"
    "</div>",
    unsafe_allow_html=True
)
st.markdown("<h1 style='text-align: center;'>Olympics Analysis</h1>", unsafe_allow_html=True)

# Sidebar
st.sidebar.title("Olympics Analysis")
user_menu = st.sidebar.radio(
    'Select an option',
    ('Medal Tally', 'Overall Analysis', 'Country-wise Analysis')
)

# Medal Tally
if user_menu == 'Medal Tally':
    st.sidebar.header("Medal Tally")
    years, country = helper.country_year_list(df)

    selected_year = st.sidebar.selectbox("Select Year", years)
    selected_country = st.sidebar.selectbox("Select Country", country)


    medal_tally = helper.fetch_medal_tally(df, selected_year, selected_country)
    if selected_year == 'Overall' and selected_country == 'Overall':
        st.title("Overall Tally")
    elif selected_year != 'Overall' and selected_country == 'Overall':
        st.title(f"Medal Tally in {selected_year} Olympics")
    elif selected_year == 'Overall' and selected_country != 'Overall':
        st.title(f"{selected_country} overall performance")
    else:
        st.title(f"{selected_country} performance in {selected_year} Olympics")

    st.table(medal_tally)

# Overall Analysis
elif user_menu == 'Overall Analysis':
    st.title("Top Statistics")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.header("Editions")
        st.subheader(df['Year'].nunique() - 1)
    with col2:
        st.header("Hosts")
        st.subheader(df['City'].nunique())
    with col3:
        st.header("Sports")
        st.subheader(df['Sport'].nunique())

    col4, col5, col6 = st.columns(3)
    with col4:
        st.header("Events")
        st.subheader(df['Event'].nunique())
    with col5:
        st.header("Nations")
        st.subheader(df['region'].nunique())
    with col6:
        st.header("Athletes")
        st.subheader(df['Name'].nunique())

    st.title("Participating Nations Over the Years")
    nations_over_time = helper.data_over_time(df, 'region')
    st.plotly_chart(px.line(nations_over_time, x="Edition", y="region"))

    st.title("Events Over the Years")
    events_over_time = helper.data_over_time(df, 'Event')
    st.plotly_chart(px.line(events_over_time, x="Edition", y="Event"))

    st.title("Athletes Over the Years")
    athletes_over_time = helper.data_over_time(df, 'Name')
    st.plotly_chart(px.line(athletes_over_time, x="Edition", y="Name"))

    st.title("Number of Events Over Time (Every Sport)")
    fig, ax = plt.subplots(figsize=(20, 20))
    x = df.drop_duplicates(['Year', 'Sport', 'Event'])
    heatmap_data = x.pivot_table(index='Sport', columns='Year', values='Event', aggfunc='count').fillna(0).astype(int)
    sns.heatmap(heatmap_data, annot=True, ax=ax)
    st.pyplot(fig)

    st.title("Most Successful Athletes")
    sport_list = df['Sport'].dropna().unique().tolist()
    sport_list.sort()
    sport_list.insert(0, 'Overall')
    selected_sport = st.selectbox('Select a Sport', sport_list)
    st.table(helper.most_successful(df, selected_sport))

# Country-wise Analysis
elif user_menu == 'Country-wise Analysis':
    st.sidebar.header('Country-wise Analysis')
    country_list = df['region'].dropna().unique().tolist()
    country_list.sort()
    selected_country = st.sidebar.selectbox('Select a Country', country_list)

    st.title(f"{selected_country} Medal Tally Over the Years")
    country_df = helper.yearwise_medal_tally(df, selected_country)
    st.plotly_chart(px.line(country_df, x="Year", y="Medal"))

    st.title(f"{selected_country} Excel in the following sports")
    pt = helper.country_event_heatmap(df, selected_country)
    fig, ax = plt.subplots(figsize=(20, 20))
    sns.heatmap(pt, annot=True, ax=ax)
    st.pyplot(fig)

    st.title(f"Top 10 athletes of {selected_country}")
    st.table(helper.most_successful_countrywise(df, selected_country))