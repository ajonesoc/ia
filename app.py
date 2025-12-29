import streamlit as st
import plotly.express as px

st.set_page_config(page_title="Interactive Plotly Demo", layout="wide")

st.title("My Interactive Plotly Chart")

df = px.data.iris()

species = st.selectbox("Choose species", df["species"].unique())

filtered = df[df["species"] == species]

fig = px.scatter(
    filtered,
    x="sepal_width",
    y="sepal_length",
    size="petal_length",
    color="species",
)

st.plotly_chart(fig, use_container_width=True)
