import pandas as pd
import plotly.graph_objects as go
import numpy as np

adult = pd.read_csv("adult.csv")
adult.columns = ["Age", "Working_Class", "Savings", "Education", "Education_Code", "Marital_Status", "Job", "Relationship", "Race", "Gender", "Capital_Gain", "Capital_Loss", "Hours", "Birthplace", "Income"]

adult.replace("?", np.nan, inplace=True)
adult.dropna(inplace=True)

cool_sum = adult.isin(["?"]).sum()
print(cool_sum)

# print(adult.info())
# print(adult.shape)

# Pie chart, Bar graph, Scatter plot, Line Graphs, Histograms

# What kind of jobs do people do?
# fig1 = go.Figure()
# fig1.add_trace(
#     go.Pie(adult["Job"], values="Job", names=adult["Job"].index, title="Different Jobs of Different People", color=adult["Job"].index)
# )
# fig1.write_html("Pie_Chart.html", auto_open=True)