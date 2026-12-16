
import streamlit as st
from predict import predict_student_performance
import pandas as pd
import plotly.express as px
import io

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)


# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Student Success AI",
    page_icon="🎓",
    layout="wide"
)


# --------------------------------------------------
# 2. APP TITLE
# --------------------------------------------------

st.title("🎓 Student Success AI")

st.markdown(
    "An academic performance analysis and student "
    "risk identification system."
)

st.sidebar.title("Student Success AI")

st.sidebar.info(
    "Upload a student dataset to analyze academic "
    "performance and identify students who may need support."
)


# --------------------------------------------------
# 3. CSV FILE UPLOAD
# --------------------------------------------------

st.header("Upload Student Dataset")

uploaded_file = st.file_uploader(
    "Upload your student CSV file",
    type=["csv"]
)

if uploaded_file is None:
    st.info("Please upload a CSV file to continue.")
    st.stop()


# --------------------------------------------------
# 4. READ AND VALIDATE DATA
# --------------------------------------------------

try:
    df = pd.read_csv(uploaded_file)

except Exception as e:
    st.error(f"Unable to read the CSV file: {e}")
    st.stop()


required_columns = [
    "student_id",
    "name",
    "attendance",
    "study_hours",
    "previous_score",
    "assignments_completed",
    "total_assignments",
    "final_score"
]

missing_columns = [
    column for column in required_columns
    if column not in df.columns
]

if missing_columns:
    st.error(
        f"Missing required columns: {', '.join(missing_columns)}"
    )
    st.stop()


if df.empty:
    st.error("The uploaded CSV file contains no student records.")
    st.stop()


# Clean student names
df["name"] = df["name"].astype(str).str.strip()


# Convert numerical columns
numeric_columns = [
    "attendance",
    "study_hours",
    "previous_score",
    "assignments_completed",
    "total_assignments",
    "final_score"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(
        df[column],
        errors="coerce"
    )


# Check for missing or invalid values
if df[required_columns].isnull().any().any():
    st.error(
        "Your dataset contains missing or invalid values. "
        "Please correct them and upload the file again."
    )
    st.stop()


# Validate assignment values
if (df["total_assignments"] <= 0).any():
    st.error("Total assignments must be greater than zero.")
    st.stop()


if (
    (df["assignments_completed"] < 0) |
    (df["assignments_completed"] > df["total_assignments"])
).any():
    st.error(
        "Assignments completed must be between zero "
        "and total assignments."
    )
    st.stop()


# Validate attendance and scores
if (
    (df["attendance"] < 0) |
    (df["attendance"] > 100)
).any():
    st.error("Attendance must be between 0 and 100.")
    st.stop()


if (
    (df["final_score"] < 0) |
    (df["final_score"] > 100)
).any():
    st.error("Final scores must be between 0 and 100.")
    st.stop()


if (
    (df["previous_score"] < 0) |
    (df["previous_score"] > 100)
).any():
    st.error("Previous scores must be between 0 and 100.")
    st.stop()


# --------------------------------------------------
# 5. ASSIGNMENT COMPLETION RATE
# --------------------------------------------------

df["completion_rate"] = (
    df["assignments_completed"] /
    df["total_assignments"]
) * 100


# --------------------------------------------------
# 6. DASHBOARD METRICS
# --------------------------------------------------

st.header("Academic Performance Dashboard")

total_students = len(df)

average_score = df["final_score"].mean()

average_attendance = df["attendance"].mean()

total_completed = df["assignments_completed"].sum()

total_assignments = df["total_assignments"].sum()

average_completion = (
    total_completed / total_assignments
) * 100


col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Students",
    total_students
)

col2.metric(
    "Average Score",
    f"{average_score:.1f}%"
)

col3.metric(
    "Average Attendance",
    f"{average_attendance:.1f}%"
)

col4.metric(
    "Assignment Completion",
    f"{average_completion:.1f}%"
)


# --------------------------------------------------
# 7. STUDENT PERFORMANCE CHART
# --------------------------------------------------

st.subheader("Student Performance")

fig1 = px.bar(
    df,
    x="name",
    y="final_score",
    color="final_score",
    title="Final Scores by Student",
    labels={
        "name": "Student",
        "final_score": "Final Score"
    }
)

st.plotly_chart(fig1, width="stretch")


# --------------------------------------------------
# 8. ATTENDANCE VS ACADEMIC PERFORMANCE
# --------------------------------------------------

st.subheader("Attendance vs Academic Performance")

fig2 = px.scatter(
    df,
    x="attendance",
    y="final_score",
    color="name",
    size="study_hours",
    hover_name="name",
    title="Attendance vs Final Score",
    labels={
        "attendance": "Attendance (%)",
        "final_score": "Final Score"
    }
)

st.plotly_chart(fig2, width="stretch")


# --------------------------------------------------
# 9. SCORE DISTRIBUTION
# --------------------------------------------------

st.subheader("Score Distribution")

fig3 = px.histogram(
    df,
    x="final_score",
    nbins=10,
    title="Distribution of Student Scores",
    labels={
        "final_score": "Final Score"
    }
)

st.plotly_chart(fig3, width="stretch")


# --------------------------------------------------
# 10. ACADEMIC RISK DETECTION
# --------------------------------------------------

st.header("Academic Risk Analysis")


def identify_risk(row):

    low_attendance = row["attendance"] < 75

    low_score = row["final_score"] < 50

    low_completion = row["completion_rate"] < 60

    risk_count = sum([
        low_attendance,
        low_score,
        low_completion
    ])

    if risk_count >= 2:
        return "At Risk"

    return "On Track"


df["risk_status"] = df.apply(
    identify_risk,
    axis=1
)


# --------------------------------------------------
# 11. RISK FACTOR IDENTIFICATION
# --------------------------------------------------

def identify_risk_factors(row):

    factors = []

    if row["attendance"] < 75:
        factors.append("Low Attendance")

    if row["final_score"] < 50:
        factors.append("Low Academic Score")

    if row["completion_rate"] < 60:
        factors.append("Low Assignment Completion")

    if not factors:
        factors.append("No major risk factors identified")

    return ", ".join(factors)


df["risk_factors"] = df.apply(
    identify_risk_factors,
    axis=1
)


# --------------------------------------------------
# 12. PERSONALIZED RECOMMENDATIONS
# --------------------------------------------------

def generate_recommendations(row):

    recommendations = []

    if row["attendance"] < 75:
        recommendations.append(
            "Improve class attendance and maintain "
            "a consistent attendance routine."
        )

    if row["final_score"] < 50:
        recommendations.append(
            "Focus on weak academic subjects and "
            "schedule additional study sessions."
        )

    if row["completion_rate"] < 60:
        recommendations.append(
            "Complete pending assignments and "
            "follow a regular assignment schedule."
        )

    if not recommendations:
        recommendations.append(
            "Maintain current academic performance "
            "and continue consistent study habits."
        )

    return recommendations


df["recommendations"] = df.apply(
    generate_recommendations,
    axis=1
)


# Refresh at-risk students after adding all new columns
at_risk = df[
    df["risk_status"] == "At Risk"
].copy()


# --------------------------------------------------
# 13. STUDENT RISK DISTRIBUTION
# --------------------------------------------------

st.subheader("Student Risk Distribution")

risk_counts = (
    df["risk_status"]
    .value_counts()
    .reset_index()
)

risk_counts.columns = [
    "Risk Status",
    "Number of Students"
]

fig4 = px.pie(
    risk_counts,
    names="Risk Status",
    values="Number of Students",
    title="At-Risk vs On-Track Students",
    hole=0.45
)

st.plotly_chart(fig4, width="stretch")


# --------------------------------------------------
# 14. STUDENTS REQUIRING ATTENTION
# --------------------------------------------------

st.subheader("Students Requiring Attention")

if not at_risk.empty:

    st.warning(
        f"{len(at_risk)} student(s) identified as At Risk."
    )

    st.dataframe(
        at_risk[
            [
                "student_id",
                "name",
                "attendance",
                "final_score",
                "completion_rate",
                "risk_status",
                "risk_factors"
            ]
        ],
        width="stretch"
    )

else:
    st.success(
        "No students are currently classified as At Risk."
    )


# --------------------------------------------------
# 15. PERSONALIZED RECOMMENDATIONS
# --------------------------------------------------

st.header("Personalized Student Recommendations")

recommendation_df = at_risk[
    [
        "student_id",
        "name",
        "risk_status",
        "risk_factors"
    ]
].copy()


recommendation_df["recommendations"] = at_risk[
    "recommendations"
].apply(
    lambda items: "\n\n".join(
        f"• {item}" for item in items
    )
)


if not recommendation_df.empty:

    st.dataframe(
        recommendation_df,
        width="stretch"
    )

else:
    st.success(
        "There are no at-risk students requiring "
        "additional recommendations."
    )


# --------------------------------------------------
# 16. PDF REPORT GENERATION
# --------------------------------------------------

def generate_pdf_report(data):

    buffer = io.BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        title="Student Report",
        author="Student Success AI"
    )

    styles = getSampleStyleSheet()

    elements = []

    total_students = len(data)

    avg_score = data["final_score"].mean()

    avg_attendance = data["attendance"].mean()

    completed = data["assignments_completed"].sum()

    total = data["total_assignments"].sum()

    completion = (completed / total) * 100

    at_risk_count = len(
        data[data["risk_status"] == "At Risk"]
    )

    on_track_count = len(
        data[data["risk_status"] == "On Track"]
    )


    # Report title
    elements.append(
        Paragraph(
            "Student Success AI - Performance Report",
            styles["Title"]
        )
    )

    elements.append(Spacer(1, 20))


    # Performance summary
    elements.append(
        Paragraph(
            "Academic Performance Summary",
            styles["Heading2"]
        )
    )

    summary_data = [
        ["Metric", "Value"],
        ["Total Students", str(total_students)],
        ["Average Score", f"{avg_score:.1f}%"],
        ["Average Attendance", f"{avg_attendance:.1f}%"],
        ["Assignment Completion", f"{completion:.1f}%"],
        ["At-Risk Students", str(at_risk_count)],
        ["On-Track Students", str(on_track_count)]
    ]

    summary_table = Table(
        summary_data,
        colWidths=[3 * inch, 2 * inch]
    )

    summary_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#3E6EE3")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("PADDING", (0, 0), (-1, -1), 8),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE")
        ])
    )

    elements.append(summary_table)

    elements.append(Spacer(1, 25))


    # At-risk student details
    elements.append(
        Paragraph(
            "At-Risk Student Details",
            styles["Heading2"]
        )
    )

    risk_data = [
        [
            "Student ID",
            "Name",
            "Score",
            "Attendance",
            "Risk Factors"
        ]
    ]

    for _, row in data[
        data["risk_status"] == "At Risk"
    ].iterrows():

        risk_data.append([
            str(row["student_id"]),
            str(row["name"]),
            f'{row["final_score"]:.1f}%',
            f'{row["attendance"]:.1f}%',
            row["risk_factors"]
        ])


    if len(risk_data) == 1:
        risk_data.append([
            "-", "No at-risk students", "-", "-", "-"
        ])


    risk_table = Table(
        risk_data,
        colWidths=[
            0.8 * inch,
            0.9 * inch,
            0.7 * inch,
            0.9 * inch,
            2.2 * inch
        ],
        repeatRows=1
    )

    risk_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#3E6EE3")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("PADDING", (0, 0), (-1, -1), 6),
            ("VALIGN", (0, 0), (-1, -1), "TOP")
        ])
    )

    elements.append(risk_table)

    elements.append(Spacer(1, 25))


    # Personalized recommendations
    elements.append(
        Paragraph(
            "Personalized Recommendations",
            styles["Heading2"]
        )
    )

    for _, row in data[
        data["risk_status"] == "At Risk"
    ].iterrows():

        elements.append(
            Paragraph(
                str(row["name"]),
                styles["Heading3"]
            )
        )

        for recommendation in row["recommendations"]:

            elements.append(
                Paragraph(
                    f"• {recommendation}",
                    styles["BodyText"]
                )
            )

            elements.append(Spacer(1, 5))


    if at_risk_count == 0:

        elements.append(
            Paragraph(
                "No students are currently classified as At Risk.",
                styles["BodyText"]
            )
        )


    document.build(elements)

    buffer.seek(0)

    return buffer


# --------------------------------------------------
# 17. DOWNLOAD PDF REPORT
# --------------------------------------------------

st.header("Download Performance Report")

pdf_file = generate_pdf_report(df)

st.download_button(
    label="📥 Download Student Report",
    data=pdf_file,
    file_name="Student_Report.pdf",
    mime="application/pdf"
)


# --------------------------------------------------
# 18. STUDENT SEARCH AND FILTER
# --------------------------------------------------

st.header("Student Search and Filter")

search_name = st.text_input(
    "Search student by name",
    placeholder="Enter student name..."
)

risk_filter = st.selectbox(
    "Filter by academic status",
    [
        "All Students",
        "At Risk",
        "On Track"
    ]
)

filtered_df = df.copy()


# Search by student name
if search_name:

    filtered_df = filtered_df[
        filtered_df["name"].str.contains(
            search_name,
            case=False,
            na=False
        )
    ]


# Filter by academic risk status
if risk_filter != "All Students":

    filtered_df = filtered_df[
        filtered_df["risk_status"] == risk_filter
    ]


st.dataframe(
    filtered_df.drop(
        columns=["recommendations"]
    ),
    width="stretch"
)

st.caption(
    f"Showing {len(filtered_df)} of {len(df)} students."
)


# --------------------------------------------------
# 19. MACHINE LEARNING - STUDENT PERFORMANCE PREDICTION
# --------------------------------------------------

st.header("🤖 Student Performance Prediction")

st.write(
    "Enter student information to estimate their final "
    "Mathematics grade using our trained Random Forest model."
)

with st.form("prediction_form"):

    col1, col2 = st.columns(2)

    with col1:
        school = st.selectbox(
            "School",
            ["GP", "MS"]
        )

        sex = st.selectbox(
            "Sex",
            ["F", "M"]
        )

        age = st.number_input(
            "Age",
            min_value=15,
            max_value=22,
            value=17
        )

        address = st.selectbox(
            "Home Address",
            ["U", "R"]
        )

        famsize = st.selectbox(
            "Family Size",
            ["LE3", "GT3"]
        )

        Pstatus = st.selectbox(
            "Parents' Cohabitation Status",
            ["T", "A"]
        )

        Medu = st.selectbox(
            "Mother's Education",
            [0, 1, 2, 3, 4]
        )

        Fedu = st.selectbox(
            "Father's Education",
            [0, 1, 2, 3, 4]
        )

        Mjob = st.selectbox(
            "Mother's Job",
            ["teacher", "health", "services", "at_home", "other"]
        )

        Fjob = st.selectbox(
            "Father's Job",
            ["teacher", "health", "services", "at_home", "other"]
        )

        reason = st.selectbox(
            "Reason for Choosing School",
            ["home", "reputation", "course", "other"]
        )

        guardian = st.selectbox(
            "Guardian",
            ["mother", "father", "other"]
        )

        traveltime = st.selectbox(
            "Travel Time",
            [1, 2, 3, 4]
        )

        studytime = st.selectbox(
            "Weekly Study Time",
            [1, 2, 3, 4]
        )

        failures = st.selectbox(
            "Past Class Failures",
            [0, 1, 2, 3]
        )

        schoolsup = st.selectbox(
            "Extra Educational Support",
            ["yes", "no"]
        )

        famsup = st.selectbox(
            "Family Educational Support",
            ["yes", "no"]
        )

        paid = st.selectbox(
            "Extra Paid Classes",
            ["yes", "no"]
        )

    with col2:

        activities = st.selectbox(
            "Extracurricular Activities",
            ["yes", "no"]
        )

        nursery = st.selectbox(
            "Attended Nursery School",
            ["yes", "no"]
        )

        higher = st.selectbox(
            "Wants Higher Education",
            ["yes", "no"]
        )

        internet = st.selectbox(
            "Internet Access at Home",
            ["yes", "no"]
        )

        romantic = st.selectbox(
            "In a Romantic Relationship",
            ["yes", "no"]
        )

        famrel = st.selectbox(
            "Family Relationship Quality",
            [1, 2, 3, 4, 5]
        )

        freetime = st.selectbox(
            "Free Time",
            [1, 2, 3, 4, 5]
        )

        goout = st.selectbox(
            "Going Out with Friends",
            [1, 2, 3, 4, 5]
        )

        Dalc = st.selectbox(
            "Workday Alcohol Consumption",
            [1, 2, 3, 4, 5]
        )

        Walc = st.selectbox(
            "Weekend Alcohol Consumption",
            [1, 2, 3, 4, 5]
        )

        health = st.selectbox(
            "Current Health",
            [1, 2, 3, 4, 5]
        )

        absences = st.number_input(
            "School Absences",
            min_value=0,
            max_value=100,
            value=2
        )

        G1 = st.number_input(
            "First Period Grade (0-20)",
            min_value=0,
            max_value=20,
            value=10
        )

        G2 = st.number_input(
            "Second Period Grade (0-20)",
            min_value=0,
            max_value=20,
            value=10
        )

    submitted = st.form_submit_button(
        "Predict Final Grade",
        type="primary"
    )


if submitted:

    student_data = {
        "school": school,
        "sex": sex,
        "age": age,
        "address": address,
        "famsize": famsize,
        "Pstatus": Pstatus,
        "Medu": Medu,
        "Fedu": Fedu,
        "Mjob": Mjob,
        "Fjob": Fjob,
        "reason": reason,
        "guardian": guardian,
        "traveltime": traveltime,
        "studytime": studytime,
        "failures": failures,
        "schoolsup": schoolsup,
        "famsup": famsup,
        "paid": paid,
        "activities": activities,
        "nursery": nursery,
        "higher": higher,
        "internet": internet,
        "romantic": romantic,
        "famrel": famrel,
        "freetime": freetime,
        "goout": goout,
        "Dalc": Dalc,
        "Walc": Walc,
        "health": health,
        "absences": absences,
        "G1": G1,
        "G2": G2
    }

    try:

        predicted_grade = predict_student_performance(
            student_data
        )

        st.subheader("Prediction Result")

        st.metric(
            "Predicted Final Grade",
            f"{predicted_grade}/20"
        )

        if predicted_grade >= 10:
            st.success(
                "The model predicts a passing final grade."
            )
        else:
            st.warning(
                "The model predicts a grade below the passing threshold."
            )

        st.caption(
            "This is an experimental model estimate, "
            "not a guaranteed academic outcome."
        )

    except Exception as e:

        st.error(
            f"Prediction failed: {e}"
        )

# --------------------------------------------------
# END OF STUDENT SUCCESS AI
# --------------------------------------------------
