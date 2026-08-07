import plotly.graph_objects as go


def risk_gauge(probability):

    fig = go.Figure(
        go.Indicator(

            mode="gauge+number",

            value=probability * 100,

            title={
                "text":
                "Attrition Risk (%)"
            },

            gauge={

                "axis":{
                    "range":[0,100]
                },


                "bar":{
                    "color":
                    "#ef4444"
                },


                "steps":[

                    {
                        "range":[0,40],
                        "color":"#22c55e"
                    },

                    {
                        "range":[40,70],
                        "color":"#facc15"
                    },

                    {
                        "range":[70,100],
                        "color":"#ef4444"
                    }
                ]
            }
        )
    )


    return fig



import plotly.graph_objects as go


def factor_chart(pipeline):


    # استخراج Random Forest

    model = pipeline.named_steps[
        "classifier"
    ]


    # استخراج أسماء Features بعد Encoding

    preprocessor = pipeline.named_steps[
        "preprocessor"
    ]


    feature_names = (
        preprocessor
        .get_feature_names_out()
    )


    importance = (
        model.feature_importances_
    )


    # دمج الاسم مع الأهمية

    features = list(
        zip(
            feature_names,
            importance
        )
    )


    # ترتيب تنازلي

    features = sorted(
        features,
        key=lambda x: x[1],
        reverse=True
    )


    # أعلى 10 عوامل

    top_features = features[:10]


    names = [

        item[0]
        .replace(
            "num__",
            ""
        )
        .replace(
            "cat__",
            ""
        )

        for item in top_features

    ]


    values = [

        round(
            item[1] * 100,
            2
        )

        for item in top_features

    ]


    fig = go.Figure(

        go.Bar(

            x=values,

            y=names,

            orientation="h"

        )

    )


    fig.update_layout(

        title=
        "Top Factors Affecting Employee Attrition",

        xaxis_title=
        "Importance (%)",

        yaxis_title=
        "Features"

    )


    return fig



def employee_profile(i=0, e=0, s=0, b=0, g=0):


    categories = [

        "Income",

        "Experience",

        "Satisfaction",

        "Balance",

        "Growth"

    ]


    values=[

        i,

        e,

        s,

        b,

        g

    ]


    fig = go.Figure(

        data=

        go.Scatterpolar(

            r=values,

            theta=categories,

            fill="toself"

        )

    )


    fig.update_layout(

        title=
        "Employee Profile"

    )


    return fig