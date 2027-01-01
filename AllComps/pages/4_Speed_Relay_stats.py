import pandas as pd
import streamlit as st

# df_Female_athlete_stats = pd.read_csv('AllComps/report_files/athlete_stats_speed_female.csv')
# df_Male_athlete_stats = pd.read_csv('AllComps/report_files/athlete_stats_speed_male.csv')
# df_wins_by_athlete_by_country = pd.read_csv('AllComps/report_files/speed_wins_by_athlete_by_country.csv')
df_last_3_years_world_cups = pd.read_csv(
    "AllComps/report_files/last_3_years_world_cups_speedrelay.csv", dtype={"Year": str}
)
df_last_3_years_world_champs = pd.read_csv(
    "AllComps/report_files/last_3_years_world_champs_speedrelay.csv"
)
df_world_speed_relay_records = pd.read_csv(
    "AllComps/report_files/speed_relay_world_records.csv"
)
df_region_africa_speed_relay_records = pd.read_csv(
    "AllComps/report_files/speed_relay_regional_records_africa.csv"
)
df_region_asia_speed_relay_records = pd.read_csv(
    "AllComps/report_files/speed_relay_regional_records_asia.csv"
)
df_region_europe_speed_relay_records = pd.read_csv(
    "AllComps/report_files/speed_relay_regional_records_europe.csv"
)
df_region_oceania_speed_relay_records = pd.read_csv(
    "AllComps/report_files/speed_relay_regional_records_oceania.csv"
)
df_region_panamerica_speed_relay_records = pd.read_csv(
    "AllComps/report_files/speed_relay_regional_records_panamerica.csv"
)

# set the indexes to start at 1
# df_Female_athlete_stats.index = df_Female_athlete_stats.index + 1
# df_Male_athlete_stats.index = df_Male_athlete_stats.index + 1
df_last_3_years_world_cups.index = df_last_3_years_world_cups.index + 1
df_last_3_years_world_champs.index = df_last_3_years_world_champs.index + 1

# generate graphs
# pic1 = px.treemap(df_wins_by_athlete_by_country,path=['Nation','Winner'],
# 			values='Wins',
# 			color='WinPercent',
# 			color_continuous_scale='RdBu')


st.set_page_config(
    page_title="Speed Relay Athlete Statistics",
    page_icon="👋",
    layout="wide",
)

st.header("Speed Relay Athlete Statistics")

tab1, tab2, tab3, tab4, tab5 = st.tabs(
    [
        "Female alltime",
        "Male alltime",
        "Tree Map",
        "Last 3 years World cups and Championships Podiums",
        "Speed Relay Records",
    ]
)

with tab1:
    # st.dataframe (df_Female_athlete_stats,
    # 	column_config={ "Unnamed: 0": st.column_config.Column("ranking")},
    # 	height=800, hide_index=True)
    st.caption(
        ":blue[The ranking is based on WC Series wins, then WChamp Golds, then WCup wins]"
    )
with tab2:
    # st.dataframe (df_Male_athlete_stats,
    # 	column_config={ "Unnamed: 0": st.column_config.Column("ranking")},
    # 	height=800, hide_index=True)
    st.caption(
        ":blue[The ranking is based on WC Series wins, then WChamp Golds, then WCup wins]"
    )
with tab3:
    # st.plotly_chart (pic1)
    st.caption(":blue[coming soon]")
with tab4:
    st.dataframe(
        df_last_3_years_world_cups,
        column_config={
            "1": st.column_config.Column("1st Team"),
            "2": st.column_config.Column("2nd Team"),
            "3": st.column_config.Column("3rd Team"),
        },
        height=750,
        hide_index=True,
    )
    # st.dataframe (df_last_3_years_world_champs,
    # 	column_config={
    # 		"Gender": st.column_config.Column("Start Date"),
    # 		"Unnamed: 1": st.column_config.Column("Event"),
    # 		"Female": st.column_config.Column("Female 1st"),
    # 		"Female.1": st.column_config.Column("2nd"),
    # 		"Female.2": st.column_config.Column("3rd"),
    # 		"Male": st.column_config.Column("Male 1st"),
    # 		"Male.1": st.column_config.Column("2nd"),
    # 		"Male.2": st.column_config.Column("3rd"),
    # 	},
    # 	height=500, hide_index=True)
    st.caption(":blue[sort on columns available]")
with tab5:
    st.subheader("World Records")
    st.dataframe(df_world_speed_relay_records, hide_index=True)
    st.subheader("African regional records")
    st.dataframe(df_region_africa_speed_relay_records, hide_index=True)
    st.subheader("Asian regional records")
    st.dataframe(df_region_asia_speed_relay_records, hide_index=True)
    st.subheader("European regional records")
    st.dataframe(df_region_europe_speed_relay_records, hide_index=True)
    st.subheader("Oceania regional records")
    st.dataframe(df_region_oceania_speed_relay_records, hide_index=True)
    st.subheader("Pan-American regional records")
    st.dataframe(df_region_panamerica_speed_relay_records, hide_index=True)

st.divider()

st.caption(
    ":violet[# You can sort any of the tables by clicking on the column header and choosing the sort direction]"
)
