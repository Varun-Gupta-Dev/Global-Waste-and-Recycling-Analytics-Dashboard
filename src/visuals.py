import pandas as pd
import plotly.express as px
from plotly.graph_objects import Figure


def create_bar_chart(
    data: pd.DataFrame,
    x_column: str,
    y_column: str,
    title: str,
) -> Figure:
    """Create a reusable Plotly bar chart."""
    return px.bar(data, x=x_column, y=y_column, title=title)


def create_horizontal_bar_chart(
    data: pd.DataFrame,
    x_column: str,
    y_column: str,
    title: str,
) -> Figure:
    """Create a readable horizontal bar chart for rankings."""
    return px.bar(
        data,
        x=x_column,
        y=y_column,
        orientation="h",
        title=title,
    ).update_layout(yaxis={"categoryorder": "total ascending"})
