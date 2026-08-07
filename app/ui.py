from nicegui import ui
import mlflow
from mlflow.tracking import MlflowClient
from app.predictor import predictor

from app.charts import (
    risk_gauge,
    employee_profile,
    factor_chart
)


prediction_history = []

def get_mlflow_info():

    try:

        client = MlflowClient()


        experiment = client.get_experiment_by_name(
            "Employee Attrition"
        )


        if experiment is None:
            return None


        runs = client.search_runs(

            experiment_ids=[
                experiment.experiment_id
            ],

            order_by=[
                "attributes.start_time DESC"
            ],

            max_results=1

        )


        if not runs:
            return None


        run = runs[0]


        return {

            "accuracy":
            round(
                run.data.metrics.get(
                    "Accuracy",
                    0
                ) * 100,
                2
            ),

            "f1":
            round(
                run.data.metrics.get(
                    "F1 Score",
                    0
                ) * 100,
                2
            ),

            "algorithm":
            run.data.params.get(
                "classifier__n_estimators",
                "Random Forest"
            )

        }


    except Exception as e:

        print(e)

        return None

    
def create_ui():


    ui.dark_mode().enable()


    # =========================
    # Sidebar
    # =========================

    with ui.left_drawer().classes(
        "bg-slate-900"
    ):


        ui.label(
            "🤖 AI HR Intelligence"
        ).classes(
            "text-2xl font-bold text-white"
        )


        ui.separator()


        ui.label(
            "⚙ General Settings"
        ).classes(
            "text-white text-lg"
        )


        ui.switch(
            "Dark Mode",
            value=True
        )


        ui.separator()


        ui.label(
            "🚀 Technical Features"
        ).classes(
            "text-white text-lg"
        )


        ui.markdown(
            """
✅ Machine Learning Model

🌲 Random Forest

🔄 ML Pipeline

📈 MLflow Tracking

⚡ Fast Prediction API

📊 Explainable Analytics
"""
        ).classes(
            "text-white"
        )

        ui.separator()


    ui.label(
        "📈 MLflow Tracking"
    ).classes(
        "text-white text-lg"
    )



    mlflow_info = get_mlflow_info()


    if mlflow_info:


        ui.label(
            f"""
    Experiment:
    Employee Attrition


    Algorithm:
    Random Forest


    Accuracy:
    {mlflow_info['accuracy']}%


    F1 Score:
    {mlflow_info['f1']}%

    """
        ).classes(
            "text-white"
        )


    else:

        ui.label(
            "No MLflow Run Found"
        ).classes(
            "text-white"
        )



    ui.link(
        "Open MLflow Dashboard",
        "http://localhost:5000"
    ).classes(
        "text-blue-300"
    )

    # =========================
    # Header
    # =========================


    ui.label(
        "Employee Attrition Intelligence"
    ).classes(
        "text-4xl font-bold mt-6"
    )


    ui.label(
        "AI Powered HR Decision Support Platform"
    ).classes(
        "text-gray-400"
    )


    # =========================
    # Tabs
    # =========================


    with ui.tabs().classes(
        "mt-6"
    ) as tabs:


        prediction_tab = ui.tab(
            "Prediction"
        )


        analytics_tab = ui.tab(
            "Analytics"
        )


        model_tab = ui.tab(
            "Model Info"
        )



    with ui.tab_panels(
        tabs,
        value=prediction_tab
    ).classes(
        "w-full"
    ):



        # =====================
        # Prediction Page
        # =====================


        with ui.tab_panel(
            prediction_tab
        ):


            with ui.card().classes(
                "w-[900px] mx-auto p-8"
            ):


                # =========================
                # Personal Information
                # =========================

                ui.label("👤 Personal Information").classes(
                    "text-xl font-bold"
                )

                with ui.row():

                    age = ui.number(
                        "Age",
                        value=30
                    )

                    distance = ui.number(
                        "Distance From Home",
                        value=5
                    )


                    marital = ui.select(
                        [
                            "Single",
                            "Married",
                            "Divorced"
                        ],
                        value="Single",
                        label="Marital Status"
                    )


                # =========================
                # Job Information
                # =========================

                ui.label("💼 Job Information").classes(
                    "text-xl font-bold mt-4"
                )


                with ui.row():

                    department = ui.select(
                        [
                            "Sales",
                            "Research & Development",
                            "Human Resources"
                        ],
                        value="Sales",
                        label="Department"
                    )


                    job_role = ui.select(
                        [
                            "Sales Executive",
                            "Research Scientist",
                            "Laboratory Technician",
                            "Manager"
                        ],
                        value="Sales Executive",
                        label="Job Role"
                    )


                    job_level = ui.number(
                        "Job Level",
                        value=1,
                        min=1,
                        max=5
                    )


                with ui.row():

                    business_travel = ui.select(
                        [
                            "Travel_Rarely",
                            "Travel_Frequently",
                            "Non-Travel"
                        ],
                        value="Travel_Rarely",
                        label="Business Travel"
                    )


                    overtime = ui.select(
                        [
                            "Yes",
                            "No"
                        ],
                        value="No",
                        label="Over Time"
                    )



                # =========================
                # Financial Information
                # =========================

                ui.label("💰 Financial Information").classes(
                    "text-xl font-bold mt-4"
                )


                with ui.row():

                    income = ui.number(
                        "Monthly Income",
                        value=5000
                    )


                    daily_rate = ui.number(
                        "Daily Rate",
                        value=1200
                    )


                    hourly_rate = ui.number(
                        "Hourly Rate",
                        value=85
                    )



                # =========================
                # Satisfaction
                # =========================

                ui.label("😊 Employee Satisfaction").classes(
                    "text-xl font-bold mt-4"
                )


                with ui.row():

                    job_satisfaction = ui.slider(
                        min=1,
                        max=4,
                        value=3
                    ).props(
                        "label"
                    )


                    environment_satisfaction = ui.slider(
                        min=1,
                        max=4,
                        value=3
                    ).props(
                        "label"
                    )


                    work_life_balance = ui.slider(
                        min=1,
                        max=4,
                        value=3
                    ).props(
                        "label"
                    )


                # =========================
                # Experience
                # =========================

                ui.label("🏢 Experience").classes(
                    "text-xl font-bold mt-4"
                )


                with ui.row():

                    total_years = ui.number(
                        "Total Working Years",
                        value=5
                    )


                    years_company = ui.number(
                        "Years At Company",
                        value=3
                    )


                    years_role = ui.number(
                        "Years In Current Role",
                        value=2
                    )


                with ui.row():

                    companies_worked = ui.number(
                        "Num Companies Worked",
                        value=2
                    )


                    years_manager = ui.number(
                        "Years With Current Manager",
                        value=2
                    )


                    years_promotion = ui.number(
                        "Years Since Last Promotion",
                        value=1
                    )

                    # Result Display

                    result = ui.label(
                        ""
                    ).classes(
                        "text-2xl font-bold mt-6"
                    )


                    probability_result = ui.label(
                        ""
                    ).classes(
                        "text-lg"
                    ) 

                def predict_employee():

                    try:

                        employee = {

                            "Age": age.value,

                            "BusinessTravel": business_travel.value,

                            "Department": department.value,

                            "DistanceFromHome": distance.value,

                            "JobLevel": job_level.value,

                            "JobRole": job_role.value,

                            "MaritalStatus": marital.value,

                            "MonthlyIncome": income.value,

                            "OverTime": overtime.value,

                            "JobSatisfaction": job_satisfaction.value,

                            "EnvironmentSatisfaction":
                                environment_satisfaction.value,

                            "WorkLifeBalance":
                                work_life_balance.value,

                            "TotalWorkingYears":
                                total_years.value,

                            "YearsAtCompany":
                                years_company.value,

                            "YearsInCurrentRole":
                                years_role.value,

                            "NumCompaniesWorked":
                                companies_worked.value,

                            "YearsWithCurrManager":
                                years_manager.value,

                            "YearsSinceLastPromotion":
                                years_promotion.value,

                            "DailyRate":
                                daily_rate.value,

                            "HourlyRate":
                                hourly_rate.value,

                            # باقي الأعمدة المطلوبة للنموذج
                            "Education": 3,
                            "EducationField": "Life Sciences",
                            "Gender": "Male",
                            "JobInvolvement": 3,
                            "PerformanceRating": 3,
                            "RelationshipSatisfaction": 3,
                            "StockOptionLevel": 0,
                            "TrainingTimesLastYear": 2,
                            "EmployeeNumber": 1001,
                            "EmployeeCount": 1,
                            "StandardHours": 80,
                            "Over18": "Y",
                            "MonthlyRate": 14000,
                            "PercentSalaryHike": 15

                        }


                        output = predictor.predict(employee)


                        result.text = (
                            f"Prediction: {output['prediction']} | "
                            f"Risk: {output['risk']}"
                        )


                        probability_result.text = (
                            f"Probability: "
                            f"{output['probability']*100:.2f}%"
                        )


                        gauge.figure = risk_gauge(
                            output["probability"]
                        )
                        gauge.update()

                        profile.figure = employee_profile(
                            i=min(employee["MonthlyIncome"] / 10000 * 100, 100),
                            e=min(employee["TotalWorkingYears"] / 20 * 100, 100),
                            s=(
                                employee["JobSatisfaction"]
                                +
                                employee["EnvironmentSatisfaction"]
                            ) / 8 * 100,
                            b=employee["WorkLifeBalance"] / 4 * 100,
                            g=min(
                                employee["YearsAtCompany"] / 10 * 100,
                                100
                            )
                        )
                        profile.update()

                        factor.figure = factor_chart(predictor.get_model())
                        factor.update()


                    except Exception as e:

                        result.text = f"❌ Error: {e}"

                        print(e)



                # زر التشغيل

                ui.button(
                    "🚀 Analyze Employee",
                    on_click=predict_employee
                ).classes(
                    "w-full mt-6"
                )

        with ui.tab_panel(
            analytics_tab
        ):
            
            with ui.card().classes(
            "w-[900px] mx-auto p-8"
            ):

                ui.label(
                    "📊 Attrition Analytics"
                ).classes(
                    "text-2xl font-bold"
                )

                # Gauge Chart
                gauge = ui.plotly(
                    risk_gauge(0)
                ).classes(
                    "w-full mt-6"
                )

                # Employee Profile Chart (اختياري)
                profile = ui.plotly(
                    employee_profile()
                ).classes(
                    "w-full mt-6"
                )

                factor = ui.plotly(
                    factor_chart(predictor.get_model())
                ).classes(
                    "w-full mt-6"
                ) 

        # =====================
        # Model Info
        # =====================


        with ui.tab_panel(
            model_tab
        ):


            ui.markdown(
                """

## Machine Learning Model

Algorithm

Random Forest Classifier


Pipeline

Data Cleaning

↓

Encoding

↓

Feature Engineering

↓

Random Forest

↓

Prediction


MLOpsMLflow Tracking Enabled

                """
            )

def start():

    create_ui()