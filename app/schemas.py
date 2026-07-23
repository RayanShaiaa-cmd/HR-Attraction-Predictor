from pydantic import BaseModel


class EmployeeInput(BaseModel):

    Age: int

    BusinessTravel: str

    Department: str

    DistanceFromHome: int

    Education: int

    EducationField: str

    EnvironmentSatisfaction: int

    Gender: str

    JobInvolvement: int

    JobLevel: int

    JobRole: str

    JobSatisfaction: int

    MaritalStatus: str

    MonthlyIncome: int

    NumCompaniesWorked: int

    OverTime: str

    PerformanceRating: int

    RelationshipSatisfaction: int

    StockOptionLevel: int

    TotalWorkingYears: int

    TrainingTimesLastYear: int

    WorkLifeBalance: int

    YearsAtCompany: int

    YearsInCurrentRole: int

    YearsSinceLastPromotion: int

    YearsWithCurrManager: int

    EmployeeNumber: int

    EmployeeCount: int

    StandardHours: int

    Over18: str

    DailyRate: int

    HourlyRate: int

    MonthlyRate: int

    PercentSalaryHike: int