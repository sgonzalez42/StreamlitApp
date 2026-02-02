import streamlit as st
import pandas as pd
import plotly.express as px

st.title("Biscayne National Park Visitor Dashboard")
st.header("This webpage is for the visitation data recorded at Biscayne National Park in from 2020 to 2024")
st.subheader("Sourced by the Department of Interior at https://irma.nps.gov/Stats/Reports/Park/BISC")
st.divider()

df = pd.read_csv("BiscayneNP_VisitMonth.csv", sep="\t")

tab1,tab2 = st.tabs(
    ["Raw Data",
     "Visitation each month by year",

    ]
)

with tab1:
    st.dataframe(df)
    st.caption("Raw data sourced from DOI, includes visitor count in each month from 2020 to 2024.")




with tab2:
    option = st.selectbox(
        "Select a month to view visitation by year",
        ("Visitors in JAN", "Visitors in FEB", "Visitors in MAR","Visitors in APR","Visitors in MAY"),
    )

    st.write("You selected:", option)



    fig1 =px.line(
        df,
        x='Year',
        y=f'{option}',
        title=f'{option} at Biscayne National Park'
    )
    st.plotly_chart(fig1)
    st.write("Line graph shown above indicates years where visitation has peaked or declined.")





