
from dash import Dash, html, dcc, Input, Output
import numpy as np
import pandas as pd
import plotly.express as px
import os

# Load Iris dataset
df = px.data.iris()

# Create Dash application
app = Dash(__name__)

# Expose server for Render
server = app.server

# Dashboard layout
app.layout = html.Div([

    html.H1(
        "Iris Flower Analysis Dashboard",
        style={"textAlign": "center"}
    ),

    html.Label("Select Flower Species"),

    dcc.Dropdown(
        id="species_dropdown",
        options=[
            {"label": "Setosa", "value": "setosa"},
            {"label": "Versicolor", "value": "versicolor"},
            {"label": "Virginica", "value": "virginica"}
        ],
        value="setosa",
        clearable=False
    ),

    html.Br(),

    # Scatter plot
    dcc.Graph(id="iris_graph"),

    # Histogram
    dcc.Graph(id="iris_histogram"),

    # Box plot
    dcc.Graph(id="iris_boxplot")

])


# Callback function
@app.callback(
    Output("iris_graph", "figure"),
    Output("iris_histogram", "figure"),
    Output("iris_boxplot", "figure"),
    Input("species_dropdown", "value")
)

def update_graph(selected_species):

    filtered_df = df[df["species"] == selected_species]

    # Scatter plot
    fig1 = px.scatter(
        filtered_df,
        x="sepal_width",
        y="sepal_length",
        color="species",
        title=f"Scatter Plot: {selected_species}"
    )

    # Histogram
    fig2 = px.histogram(
        filtered_df,
        x="petal_length",
        color="species",
        title=f"Petal Length Distribution: {selected_species}"
    )

    # Box plot
    fig3 = px.box(
        filtered_df,
        y="petal_width",
        color="species",
        title=f"Petal Width Analysis: {selected_species}"
    )

    return fig1, fig2, fig3


# Run application
if __name__ == "__main__":

    port = int(os.environ.get("PORT", 8050))

    app.run(
        host="0.0.0.0",
        port=port,
        debug=False
    )
