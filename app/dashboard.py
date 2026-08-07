# from nicegui import ui
# import plotly.graph_objects as go


# def create_gauge(probability):

#     fig = go.Figure(
#         go.Indicator(
#             mode="gauge+number",
#             value=probability * 100,
#             title={
#                 "text": "Attrition Probability"
#             },
#             gauge={
#                 "axis": {
#                     "range": [0, 100]
#                 },
#                 "bar": {
#                     "color": "#ef4444"
#                 },
#                 "steps": [
#                     {
#                         "range": [0, 40],
#                         "color": "#22c55e"
#                     },
#                     {
#                         "range": [40, 70],
#                         "color": "#f59e0b"
#                     },
#                     {
#                         "range": [70, 100],
#                         "color": "#ef4444"
#                     }
#                 ]
#             }
#         )
#     )


#     return fig



# def stat_card(title, value, icon):

#     with ui.card().classes(
#         "w-60 p-5 shadow-lg"
#     ):

#         ui.label(icon).classes(
#             "text-3xl"
#         )

#         ui.label(title).classes(
#             "text-gray-400"
#         )

#         ui.label(value).classes(
#             "text-3xl font-bold"
#         )