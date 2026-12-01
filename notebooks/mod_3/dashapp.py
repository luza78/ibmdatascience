# Import required libraries
import pandas as pd
import dash
from dash import html
from dash import dcc
from dash.dependencies import Input, Output
import plotly.express as px

# Read the airline data into pandas dataframe
spacex_df = pd.read_csv("spacex_launch_dash.csv")
max_payload = spacex_df['Payload Mass (kg)'].max()
min_payload = spacex_df['Payload Mass (kg)'].min()

# Create a dash application
app = dash.Dash(__name__)

# Create an app layout
app.layout = html.Div(children=[html.H1('SpaceX Launch Records Dashboard',
                                        style={'textAlign': 'center', 'color': '#503D36',
                                               'font-size': 40}),
                                # TASK 1: Add a dropdown list to enable Launch Site selection
                                # The default select value is for ALL sites
                                # dcc.Dropdown(id='site-dropdown',...)
                                 dcc.Dropdown(id='site-dropdown',
                                options=[
                                    {'label': 'All Sites', 'value': 'ALL'},
                                    {'label': 'CCAFS LC-40', 'value': 'CCAFS LC-40'},
                                    {'label': 'VAFB SLC-4E', 'value': 'VAFB SLC-4E'},
                                    {'label': 'KSC LC-39A', 'value': 'KSC LC-39A'},
                                    {'label': 'CCAFS SLC-40', 'value': 'CCAFS SLC-40'},
                                ],
                                value='ALL',
                                placeholder="place holder here",
                                searchable=True
                                ),

                                html.Br(),

                                # TASK 2: Add a pie chart to show the total successful launches count for all sites
                                # If a specific launch site was selected, show the Success vs. Failed counts for the site
                                # Function decorator to specify function input and output
                                html.Div(dcc.Graph(id='success-pie-chart')),
                                html.Br(),

                                html.P("Payload range (Kg):"),
                                # TASK 3: Add a slider to select payload range
                                dcc.RangeSlider(id='payload-slider', min=0, max=10000, step=1000, value=[0, 10000]),

                                # TASK 4: Add a scatter chart to show the correlation between payload and launch success
                                html.Div(dcc.Graph(id='success-payload-scatter-chart')),
                                ])

# TASK 2:
# Add a callback function for `site-dropdown` as input, `success-pie-chart` as output
# Function decorator to specify function input and output
@app.callback(Output(component_id='success-pie-chart', component_property='figure'),
              Input(component_id='site-dropdown', component_property='value'))
def get_pie_chart(entered_site):
    filtered_df = spacex_df
    if entered_site == 'ALL':
        fig = px.pie(filtered_df, values='class', 
        names='Launch Site', 
        title='All Site Launches')
    elif entered_site == 'CCAFS LC-40':
        filtered_df = spacex_df[spacex_df['Launch Site'] == 'CCAFS LC-40']
        fig = px.pie(filtered_df, 
        names='class', 
        title='CCAFS LC-40 Launches')
    elif entered_site == 'VAFB SLC-4E':
        filtered_df = spacex_df[spacex_df['Launch Site'] == 'VAFB SLC-4E']
        fig = px.pie(filtered_df, 
        names='class', 
        title='VAFB SLC-4E Launches')
    elif entered_site == 'KSC LC-39A':
        filtered_df = spacex_df[spacex_df['Launch Site'] == 'KSC LC-39A']
        fig = px.pie(filtered_df, 
        names='class', 
        title='KSC LC-39A Launches')
    elif entered_site == 'CCAFS SLC-40':
        filtered_df = spacex_df[spacex_df['Launch Site'] == 'CCAFS SLC-40']  
        fig = px.pie(filtered_df, 
        names='class', 
        title='CCAFS SLC-40 Launches')      
    
    return fig

# TASK 4:
# Add a callback function for `site-dropdown` and `payload-slider` as inputs, `success-payload-scatter-chart` as output
@app.callback(Output(component_id='success-payload-scatter-chart', component_property='figure'),
              [Input(component_id='site-dropdown', component_property='value'), Input(component_id='payload-slider', component_property='value')])
def get_scatter_plot(entered_site, payload_weight):
    filter_cond = (spacex_df['Payload Mass (kg)'] >= payload_weight[0]) & (spacex_df['Payload Mass (kg)'] <= payload_weight[1])
    filtered_df = spacex_df[filter_cond]
    if entered_site == 'ALL':
        fig = px.scatter(filtered_df,
        x = 'Payload Mass (kg)',
        y = 'class',
        color= 'Booster Version Category', 
        title='All Site Launches & Payload Mass')
    elif entered_site == 'CCAFS LC-40':
        fig = px.scatter(filtered_df[filtered_df['Launch Site'] == 'CCAFS LC-40'],
        x = 'Payload Mass (kg)',
        y = 'class',
        color= 'Booster Version Category', 
        title='CCAFS LC-40 Launches & Payload Mass')
    elif entered_site == 'VAFB SLC-4E':
        fig = px.scatter(filtered_df[filtered_df['Launch Site'] == 'VAFB SLC-4E'],
        x = 'Payload Mass (kg)',
        y = 'class',
        color= 'Booster Version Category', 
        title='VAFB SLC-4E Launches & Payload Mass')
    elif entered_site == 'KSC LC-39A':
        fig = px.scatter(filtered_df[filtered_df['Launch Site'] == 'KSC LC-39A'],
        x = 'Payload Mass (kg)',
        y = 'class',
        color= 'Booster Version Category', 
        title='KSC LC-39A Launches & Payload Mass')
    elif entered_site == 'CCAFS SLC-40':
        fig = px.scatter(filtered_df[filtered_df['Launch Site'] == 'CCAFS SLC-40'],
        x = 'Payload Mass (kg)',
        y = 'class',
        color= 'Booster Version Category', 
        title='CCAFS SLC-40 Launches & Payload Mass')
    
    return fig

# Run the app
if __name__ == '__main__':
    app.run()
