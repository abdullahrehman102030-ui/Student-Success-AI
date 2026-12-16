
import streamlit as st
import pandas as pd
import plotly.express as px
import io

from predict import predict_student_performance

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    PageBreak
)


# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Student Success AI",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==================================================
# 2. CUSTOM DESIGN
# ==================================================

st.markdown("""
<style>

/* --------------------------------
   GLOBAL BACKGROUND AND SPACING
-------------------------------- */

.stApp {
    background-color: #F5F7FC;
}

.block-container {
    padding-top: 4.5rem;
    padding-bottom: 3rem;
    max-width: 1500px;
}

/* --------------------------------
   TYPOGRAPHY
-------------------------------- */

h1, h2, h3, h4, h5 {
    color: #172B4D !important;
    font-family: 'Inter', sans-serif;
    font-weight: 700 !important;
}

p, li {
    color: #344054 !important;
    font-family: 'Inter', sans-serif;
    line-height: 1.6;
}

/* Captions */

.stCaption,
[data-testid="stCaptionContainer"] {
    color: #52627A !important;
}

[data-testid="stCaptionContainer"] p {
    color: #52627A !important;
}

/* Form labels */

label,
.stTextInput label,
.stNumberInput label,
.stSelectbox label,
.stMultiSelect label {
    color: #344054 !important;
    font-weight: 500 !important;
}

/* --------------------------------
   SIDEBAR
-------------------------------- */

section[data-testid="stSidebar"] {
    background-color: #FFFFFF;
    border-right: 1px solid #E1E7F0;
}

section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 {
    color: #172B4D !important;
}

section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] span {
    color: #344054;
}

/* Sidebar information box: dark blue + cream text */

section[data-testid="stSidebar"] div[data-testid="stAlert"] {
    background-color: #243B63 !important;
    border: 1px solid #243B63 !important;
    border-radius: 10px;
}

section[data-testid="stSidebar"] div[data-testid="stAlert"] p,
section[data-testid="stSidebar"] div[data-testid="stAlert"] span,
section[data-testid="stSidebar"] div[data-testid="stAlert"] [data-testid="stMarkdownContainer"] {
    color: #F5EBD8 !important;
    font-weight: 500 !important;
}

/* --------------------------------
   METRIC CARDS
-------------------------------- */

div[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #E1E7F0;
    padding: 22px 20px;
    border-radius: 14px;
    box-shadow: 0 2px 8px rgba(23, 43, 77, 0.04);
}

div[data-testid="stMetricLabel"] {
    color: #52627A !important;
    font-size: 14px;
    font-weight: 600;
}

div[data-testid="stMetricValue"] {
    color: #315CCB !important;
    font-size: 28px;
    font-weight: 700;
}

/* --------------------------------
   BUTTONS — NAVY BLUE + CREAM
-------------------------------- */

.stButton > button,
.stDownloadButton > button,
.stFormSubmitButton > button {
    background-color: #243B63;
    color: #F5EBD8 !important;
    border: 1px solid #243B63;
    border-radius: 9px;
    padding: 10px 18px;
    font-weight: 600;
    transition: 0.2s ease;
}

.stButton > button:hover,
.stDownloadButton > button:hover,
.stFormSubmitButton > button:hover {
    background-color: #172B4D;
    border-color: #172B4D;
    color: #F5EBD8 !important;
}

/* --------------------------------
   INPUT FIELDS
-------------------------------- */

.stTextInput input,
.stNumberInput input,
.stSelectbox div[data-baseweb="select"] {
    border-radius: 8px;
    color: #172B4D !important;
    background-color: #FFFFFF;
}

.stTextInput input::placeholder {
    color: #7A8498 !important;
}

/* --------------------------------
   TABLES
-------------------------------- */

div[data-testid="stDataFrame"] {
    border: 1px solid #E1E7F0;
    border-radius: 12px;
    overflow: hidden;
}

/* --------------------------------
   FILE UPLOADER
-------------------------------- */

div[data-testid="stFileUploader"] {
    background-color: #FFFFFF;
    border: 1px dashed #A9BCE0;
    border-radius: 12px;
    padding: 15px;
}

/* --------------------------------
   TABS
-------------------------------- */

button[data-baseweb="tab"] {
    color: #52627A;
    font-weight: 600;
}

button[data-baseweb="tab"][aria-selected="true"] {
    color: #315CCB;
}

/* --------------------------------
   FORMS AND CONTAINERS
-------------------------------- */

div[data-testid="stForm"] {
    background-color: #FFFFFF;
    border: 1px solid #E1E7F0;
    border-radius: 14px;
    padding: 22px;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    border-color: #E1E7F0;
    border-radius: 14px;
}

/* --------------------------------
   ALERTS — DARK BLUE + CREAM
-------------------------------- */

div[data-testid="stAlert"] {
    background-color: #243B63 !important;
    border: 1px solid #243B63 !important;
    border-radius: 10px;
}

div[data-testid="stAlert"] p,
div[data-testid="stAlert"] span,
div[data-testid="stAlert"] [data-testid="stMarkdownContainer"] {
    color: #F5EBD8 !important;
}

/* --------------------------------
   DIVIDERS
-------------------------------- */

hr {
    border-color: #E1E7F0;
}

/* --------------------------------
   STREAMLIT CHROME
-------------------------------- */

#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# 3. APP HEADER
# ==================================================

st.markdown(
    '<div style="height: 12px;"></div>',
    unsafe_allow_html=True
)

st.caption("ACADEMIC INTELLIGENCE PLATFORM")

st.title("Student Success AI")

st.markdown(
    "Transforming student data into meaningful "
    "academic insights and actionable recommendations."
)

st.divider()


# ==================================================
# 4. REQUIRED DATASET COLUMNS
# ==================================================

REQUIRED_COLUMNS = [
    "student_id",
    "name",
    "attendance",
    "study_hours",
    "previous_score",
    "assignments_completed",
    "total_assignments",
    "final_score"
]

NUMERIC_COLUMNS = [
    "attendance",
    "study_hours",
    "previous_score",
    "assignments_completed",
    "total_assignments",
    "final_score"
]


# ==================================================
# 5. RISK ANALYSIS FUNCTIONS
# ==================================================

def calculate_completion_rate(row):

    total = row["total_assignments"]

    if total <= 0:
        return 0

    return (
        row["assignments_completed"] / total
    ) * 100


def identify_risk_factors(row):

    factors = []

    if row["attendance"] < 75:
        factors.append("Low attendance")

    if row["final_score"] < 50:
        factors.append("Low final score")

    if row["completion_rate"] < 60:
        factors.append("Low assignment completion")

    return factors


def classify_risk(row):

    conditions = [
        row["attendance"] < 75,
        row["final_score"] < 50,
        row["completion_rate"] < 60
    ]

    if sum(conditions) >= 2:
        return "At Risk"

    return "On Track"


def generate_recommendations(row):

    recommendations = []

    if row["attendance"] < 75:
        recommendations.append(
            "Improve class attendance and maintain a regular study routine."
        )

    if row["final_score"] < 50:
        recommendations.append(
            "Provide additional academic support and arrange subject-focused practice."
        )

    if row["completion_rate"] < 60:
        recommendations.append(
            "Complete pending assignments and follow a weekly submission schedule."
        )

    if not recommendations:
        recommendations.append(
            "Maintain current academic performance and continue consistent learning habits."
        )

    return recommendations


def prepare_dataset(data):

    data = data.copy()

    for column in NUMERIC_COLUMNS:
        data[column] = pd.to_numeric(
            data[column],
            errors="coerce"
        )

    data = data.dropna(subset=REQUIRED_COLUMNS)

    if data.empty:
        raise ValueError(
            "The uploaded dataset does not contain valid student records."
        )

    data["completion_rate"] = data.apply(
        calculate_completion_rate,
        axis=1
    )

    data["risk_status"] = data.apply(
        classify_risk,
        axis=1
    )

    data["risk_factors"] = data.apply(
        identify_risk_factors,
        axis=1
    )

    data["recommendations"] = data.apply(
        generate_recommendations,
        axis=1
    )

    return data


# ==================================================
# 6. PDF REPORT GENERATION
# ==================================================

def generate_pdf_report(data):

    buffer = io.BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "CustomTitle",
        parent=styles["Title"],
        fontSize=22,
        textColor=colors.HexColor("#172B4D"),
        spaceAfter=12
    )

    heading_style = ParagraphStyle(
        "CustomHeading",
        parent=styles["Heading2"],
        fontSize=14,
        textColor=colors.HexColor("#315CCB"),
        spaceBefore=12,
        spaceAfter=8
    )

    normal_style = ParagraphStyle(
        "CustomNormal",
        parent=styles["Normal"],
        fontSize=9,
        leading=13,
        textColor=colors.HexColor("#344054")
    )

    story = []

    story.append(
        Paragraph("Student Success AI", title_style)
    )

    story.append(
        Paragraph(
            "Student Academic Performance Report",
            normal_style
        )
    )

    story.append(Spacer(1, 18))

    total_students = len(data)
    average_score = data["final_score"].mean()
    average_attendance = data["attendance"].mean()
    average_completion = data["completion_rate"].mean()

    at_risk_count = (
        data["risk_status"] == "At Risk"
    ).sum()

    on_track_count = (
        data["risk_status"] == "On Track"
    ).sum()

    story.append(
        Paragraph("Performance Overview", heading_style)
    )

    overview_data = [
        ["Metric", "Value"],
        ["Total Students", str(total_students)],
        ["Average Final Score", f"{average_score:.2f}"],
        ["Average Attendance", f"{average_attendance:.2f}%"],
        ["Average Assignment Completion", f"{average_completion:.2f}%"]
    ]

    overview_table = Table(
        overview_data,
        colWidths=[3.5 * inch, 2 * inch]
    )

    overview_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0),
             colors.HexColor("#315CCB")),
            ("TEXTCOLOR", (0, 0), (-1, 0),
             colors.HexColor("#F5EBD8")),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("GRID", (0, 0), (-1, -1), 0.4,
             colors.HexColor("#DCE3EF")),
            ("BACKGROUND", (0, 1), (-1, -1),
             colors.HexColor("#F5F7FC")),
            ("TEXTCOLOR", (0, 1), (-1, -1),
             colors.HexColor("#344054")),
            ("PADDING", (0, 0), (-1, -1), 8)
        ])
    )

    story.append(overview_table)
    story.append(Spacer(1, 20))

    story.append(
        Paragraph("Academic Risk Analysis", heading_style)
    )

    risk_data = [
        ["Risk Category", "Number of Students"],
        ["At Risk", str(at_risk_count)],
        ["On Track", str(on_track_count)]
    ]

    risk_table = Table(
        risk_data,
        colWidths=[3.5 * inch, 2 * inch]
    )

    risk_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0),
             colors.HexColor("#315CCB")),
            ("TEXTCOLOR", (0, 0), (-1, 0),
             colors.HexColor("#F5EBD8")),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("GRID", (0, 0), (-1, -1), 0.4,
             colors.HexColor("#DCE3EF")),
            ("BACKGROUND", (0, 1), (-1, -1),
             colors.HexColor("#F5F7FC")),
            ("TEXTCOLOR", (0, 1), (-1, -1),
             colors.HexColor("#344054")),
            ("PADDING", (0, 0), (-1, -1), 8)
        ])
    )

    story.append(risk_table)
    story.append(Spacer(1, 20))

    story.append(
        Paragraph("Students Requiring Attention", heading_style)
    )

    at_risk_students = data[
        data["risk_status"] == "At Risk"
    ]

    at_risk_table_data = [
        [
            "Student ID",
            "Name",
            "Final Score",
            "Attendance"
        ]
    ]

    for _, row in at_risk_students.iterrows():

        at_risk_table_data.append([
            str(row["student_id"]),
            str(row["name"]),
            f'{row["final_score"]:.1f}',
            f'{row["attendance"]:.1f}%'
        ])

    if len(at_risk_table_data) == 1:

        at_risk_table_data.append([
            "-",
            "No at-risk students",
            "-",
            "-"
        ])

    at_risk_table = Table(
        at_risk_table_data,
        colWidths=[
            1.1 * inch,
            2.1 * inch,
            1.1 * inch,
            1.2 * inch
        ],
        repeatRows=1
    )

    at_risk_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0),
             colors.HexColor("#315CCB")),
            ("TEXTCOLOR", (0, 0), (-1, 0),
             colors.HexColor("#F5EBD8")),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("GRID", (0, 0), (-1, -1), 0.4,
             colors.HexColor("#DCE3EF")),
            ("BACKGROUND", (0, 1), (-1, -1),
             colors.HexColor("#F5F7FC")),
            ("TEXTCOLOR", (0, 1), (-1, -1),
             colors.HexColor("#344054")),
            ("PADDING", (0, 0), (-1, -1), 7)
        ])
    )

    story.append(at_risk_table)
    story.append(Spacer(1, 20))

    story.append(
        Paragraph(
            "Personalized Recommendations",
            heading_style
        )
    )

    for _, row in at_risk_students.iterrows():

        story.append(
            Paragraph(
                f'<b>{row["name"]} ({row["student_id"]})</b>',
                normal_style
            )
        )

        for recommendation in row["recommendations"]:

            story.append(
                Paragraph(
                    f"&bull; {recommendation}",
                    normal_style
                )
            )

        story.append(Spacer(1, 8))

    if at_risk_students.empty:

        story.append(
            Paragraph(
                "No students are currently classified as At Risk.",
                normal_style
            )
        )

    document.build(story)

    buffer.seek(0)

    return buffer


# ==================================================
# 7. SIDEBAR
# ==================================================

st.sidebar.caption("ACADEMIC INTELLIGENCE")

st.sidebar.subheader("Student Success AI")

st.sidebar.markdown(
    "Your academic performance analytics workspace."
)

st.sidebar.divider()

st.sidebar.info(
    "Upload a student dataset to analyze academic "
    "performance and identify students who may need support."
)

uploaded_file = st.sidebar.file_uploader(
    "Upload Student Dataset",
    type=["csv"]
)

st.sidebar.divider()

st.sidebar.caption("Version 1.0 | Student Analytics")


# ==================================================
# 8. DATASET PROCESSING
# ==================================================

if uploaded_file is None:

    st.info(
        "Upload your student CSV dataset from the sidebar "
        "to begin the academic performance analysis."
    )

    st.markdown("### Getting started")

    st.write(
        "Your dataset should contain the following columns:"
    )

    st.code(
        "student_id, name, attendance, study_hours, "
        "previous_score, assignments_completed, "
        "total_assignments, final_score",
        language="text"
    )

    st.markdown(
        """
        **Your dashboard will provide:**

        - Academic performance overview
        - Student risk identification
        - Personalized recommendations
        - Student-level analysis
        - Downloadable PDF reports
        - AI-based final grade prediction
        """
    )

    st.stop()


try:

    raw_data = pd.read_csv(uploaded_file)

except Exception as error:

    st.error(f"Unable to read the uploaded CSV file: {error}")

    st.stop()


missing_columns = [
    column
    for column in REQUIRED_COLUMNS
    if column not in raw_data.columns
]

if missing_columns:

    st.error(
        "Your dataset is missing the following required columns: "
        + ", ".join(missing_columns)
    )

    st.stop()


try:

    data = prepare_dataset(raw_data)

except Exception as error:

    st.error(f"Dataset processing error: {error}")

    st.stop()


if data.empty:

    st.error("No valid student records were found.")

    st.stop()


# ==================================================
# 9. DASHBOARD METRICS
# ==================================================

total_students = len(data)

average_score = data["final_score"].mean()

average_attendance = data["attendance"].mean()

at_risk_count = (
    data["risk_status"] == "At Risk"
).sum()

on_track_count = (
    data["risk_status"] == "On Track"
).sum()

average_completion = data["completion_rate"].mean()


# ==================================================
# 10. NAVIGATION TABS
# ==================================================

overview_tab, insights_tab, explorer_tab, reports_tab, prediction_tab = st.tabs([
    "Overview",
    "Student Insights",
    "Student Explorer",
    "Reports",
    "AI Prediction"
])


# ==================================================
# 11. OVERVIEW TAB
# ==================================================

with overview_tab:

    st.subheader("Performance Overview")

    st.caption(
        "A high-level view of student academic performance."
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.metric(
            "Total Students",
            total_students
        )

    with col2:

        st.metric(
            "Average Final Score",
            f"{average_score:.1f}"
        )

    with col3:

        st.metric(
            "Average Attendance",
            f"{average_attendance:.1f}%"
        )

    with col4:

        st.metric(
            "Students At Risk",
            at_risk_count
        )

    st.divider()

    st.subheader("Academic Performance Analytics")

    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:

        st.markdown("**Final Score Distribution**")

        fig1 = px.histogram(
            data,
            x="final_score",
            nbins=10,
            color_discrete_sequence=["#3E6EE3"],
            labels={
                "final_score": "Final Score",
                "count": "Number of Students"
            }
        )

        fig1.update_layout(
            template="plotly_white",
            height=350,
            margin=dict(l=20, r=20, t=20, b=20),
            showlegend=False
        )

        st.plotly_chart(
            fig1,
            use_container_width=True
        )

    with chart_col2:

        st.markdown("**Attendance vs Academic Performance**")

        fig2 = px.scatter(
            data,
            x="attendance",
            y="final_score",
            color="risk_status",
            color_discrete_map={
                "At Risk": "#E16B6B",
                "On Track": "#3E6EE3"
            },
            hover_data=["name", "student_id"],
            labels={
                "attendance": "Attendance (%)",
                "final_score": "Final Score",
                "risk_status": "Academic Status"
            }
        )

        fig2.update_layout(
            template="plotly_white",
            height=350,
            margin=dict(l=20, r=20, t=20, b=20)
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

    chart_col3, chart_col4 = st.columns(2)

    with chart_col3:

        st.markdown("**Assignment Completion Rate**")

        fig3 = px.bar(
            data,
            x="name",
            y="completion_rate",
            color="risk_status",
            color_discrete_map={
                "At Risk": "#E16B6B",
                "On Track": "#3E6EE3"
            },
            labels={
                "name": "Student",
                "completion_rate": "Completion Rate (%)",
                "risk_status": "Academic Status"
            }
        )

        fig3.update_layout(
            template="plotly_white",
            height=350,
            margin=dict(l=20, r=20, t=20, b=20),
            xaxis_tickangle=-35
        )

        st.plotly_chart(
            fig3,
            use_container_width=True
        )

    with chart_col4:

        st.markdown("**Student Risk Distribution**")

        risk_distribution = (
            data["risk_status"]
            .value_counts()
            .reset_index()
        )

        risk_distribution.columns = [
            "risk_status",
            "students"
        ]

        fig4 = px.pie(
            risk_distribution,
            names="risk_status",
            values="students",
            color="risk_status",
            color_discrete_map={
                "At Risk": "#E16B6B",
                "On Track": "#3E6EE3"
            },
            hole=0.55
        )

        fig4.update_layout(
            template="plotly_white",
            height=350,
            margin=dict(l=20, r=20, t=20, b=20)
        )

        st.plotly_chart(
            fig4,
            use_container_width=True
        )

    st.divider()

    st.subheader("Recent Student Records")

    st.dataframe(
        data[
            [
                "student_id",
                "name",
                "attendance",
                "final_score",
                "completion_rate",
                "risk_status"
            ]
        ].head(10),
        use_container_width=True,
        hide_index=True
    )


# ==================================================
# 12. STUDENT INSIGHTS TAB
# ==================================================

with insights_tab:

    st.subheader("Student Insights")

    st.caption(
        "Identify students who may need additional academic support."
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Students At Risk",
            at_risk_count
        )

    with col2:

        st.metric(
            "Students On Track",
            on_track_count
        )

    with col3:

        st.metric(
            "Average Completion",
            f"{average_completion:.1f}%"
        )

    st.divider()

    st.markdown("### Academic Risk Identification")

    st.write(
        "Students are classified as At Risk when at least "
        "two of the following conditions are met:"
    )

    st.markdown(
        """
        - Attendance below 75%.
        - Final score below 50.
        - Assignment completion below 60%.
        """
    )

    at_risk_students = data[
        data["risk_status"] == "At Risk"
    ]

    if not at_risk_students.empty:

        st.markdown("### Students Requiring Attention")

        for _, student in at_risk_students.iterrows():

            with st.container(border=True):

                st.markdown(
                    f"**{student['name']}** "
                    f"({student['student_id']})"
                )

                st.caption("At Risk")

                col1, col2, col3 = st.columns(3)

                with col1:

                    st.metric(
                        "Final Score",
                        f"{student['final_score']:.1f}"
                    )

                with col2:

                    st.metric(
                        "Attendance",
                        f"{student['attendance']:.1f}%"
                    )

                with col3:

                    st.metric(
                        "Assignment Completion",
                        f"{student['completion_rate']:.1f}%"
                    )

                st.markdown("**Identified Risk Factors**")

                if student["risk_factors"]:

                    for factor in student["risk_factors"]:

                        st.markdown(f"- {factor}")

                st.markdown("**Personalized Recommendations**")

                for recommendation in student["recommendations"]:

                    st.markdown(f"- {recommendation}")

    else:

        st.success(
            "Excellent! No students are currently classified as At Risk."
        )

    st.divider()

    st.markdown("### Students On Track")

    on_track_students = data[
        data["risk_status"] == "On Track"
    ]

    st.dataframe(
        on_track_students[
            [
                "student_id",
                "name",
                "attendance",
                "final_score",
                "completion_rate"
            ]
        ],
        use_container_width=True,
        hide_index=True
    )


# ==================================================
# 13. STUDENT EXPLORER TAB
# ==================================================

with explorer_tab:

    st.subheader("Student Explorer")

    st.caption(
        "Search, filter, and review individual student records."
    )

    search_col, filter_col = st.columns([2, 1])

    with search_col:

        search_query = st.text_input(
            "Search by Student Name or ID",
            placeholder="Enter student name or ID..."
        )

    with filter_col:

        selected_status = st.selectbox(
            "Filter by Academic Status",
            [
                "All Students",
                "At Risk",
                "On Track"
            ]
        )

    filtered_data = data.copy()

    if search_query:

        search_query = search_query.strip().lower()

        filtered_data = filtered_data[
            filtered_data["name"]
            .astype(str)
            .str.lower()
            .str.contains(search_query, na=False)
            |
            filtered_data["student_id"]
            .astype(str)
            .str.lower()
            .str.contains(search_query, na=False)
        ]

    if selected_status != "All Students":

        filtered_data = filtered_data[
            filtered_data["risk_status"] == selected_status
        ]

    st.markdown(
        f"**{len(filtered_data)} student record(s) found**"
    )

    st.dataframe(
        filtered_data[
            [
                "student_id",
                "name",
                "attendance",
                "study_hours",
                "previous_score",
                "assignments_completed",
                "total_assignments",
                "completion_rate",
                "final_score",
                "risk_status"
            ]
        ],
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    st.markdown("### Individual Student Details")

    if not filtered_data.empty:

        student_options = filtered_data.apply(
            lambda row: (
                f"{row['name']} ({row['student_id']})"
            ),
            axis=1
        ).tolist()

        selected_student = st.selectbox(
            "Select a Student",
            student_options
        )

        selected_index = student_options.index(
            selected_student
        )

        student = filtered_data.iloc[selected_index]

        col1, col2, col3 = st.columns(3)

        with col1:

            st.metric(
                "Final Score",
                f"{student['final_score']:.1f}"
            )

        with col2:

            st.metric(
                "Attendance",
                f"{student['attendance']:.1f}%"
            )

        with col3:

            st.metric(
                "Assignment Completion",
                f"{student['completion_rate']:.1f}%"
            )

        st.markdown(
            f"**Academic Status:** {student['risk_status']}"
        )

        st.markdown("**Risk Factors**")

        if student["risk_factors"]:

            for factor in student["risk_factors"]:

                st.write(f"- {factor}")

        else:

            st.write("No major risk factors identified.")

        st.markdown("**Recommendations**")

        for recommendation in student["recommendations"]:

            st.write(f"- {recommendation}")

    else:

        st.info("No student records match your search.")


# ==================================================
# 14. REPORTS TAB
# ==================================================

with reports_tab:

    st.subheader("Performance Reports")

    st.caption(
        "Generate a downloadable PDF report from the uploaded dataset."
    )

    st.markdown("### Report Summary")

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.metric(
            "Total Students",
            total_students
        )

    with col2:

        st.metric(
            "Average Score",
            f"{average_score:.1f}"
        )

    with col3:

        st.metric(
            "Average Attendance",
            f"{average_attendance:.1f}%"
        )

    with col4:

        st.metric(
            "Students At Risk",
            at_risk_count
        )

    st.divider()

    st.markdown("### Generate PDF Report")

    st.write(
        "The report includes the performance overview, "
        "academic risk analysis, at-risk student records, "
        "and personalized recommendations."
    )

    if st.button(
        "Generate Performance Report",
        use_container_width=False
    ):

        try:

            pdf_file = generate_pdf_report(data)

            st.download_button(
                label="Download Performance Report",
                data=pdf_file,
                file_name="Student_Report.pdf",
                mime="application/pdf"
            )

            st.success(
                "Your performance report has been generated successfully."
            )

        except Exception as error:

            st.error(
                f"Unable to generate the PDF report: {error}"
            )


# ==================================================
# 15. AI PREDICTION TAB
# ==================================================

with prediction_tab:

    st.subheader("AI Student Performance Prediction")

    st.caption(
        "Estimate a student's final Mathematics grade "
        "using the trained machine learning model."
    )

    st.info(
        "This prediction uses the UCI Student Performance dataset. "
        "The predicted grade is on a 0–20 scale and should be treated "
        "as an experimental estimate, not a guaranteed result."
    )

    st.divider()

    st.markdown("### Student Information")

    with st.form("prediction_form"):

        col1, col2, col3 = st.columns(3)

        with col1:

            school = st.selectbox(
                "School",
                ["GP", "MS"]
            )

            sex = st.selectbox(
                "Gender",
                ["F", "M"]
            )

            age = st.number_input(
                "Age",
                min_value=15,
                max_value=22,
                value=18
            )

            address = st.selectbox(
                "Home Address Type",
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
                [
                    "teacher",
                    "health",
                    "services",
                    "at_home",
                    "other"
                ]
            )

            Fjob = st.selectbox(
                "Father's Job",
                [
                    "teacher",
                    "health",
                    "services",
                    "at_home",
                    "other"
                ]
            )

            reason = st.selectbox(
                "Reason for Choosing School",
                [
                    "home",
                    "reputation",
                    "course",
                    "other"
                ]
            )

        with col2:

            guardian = st.selectbox(
                "Guardian",
                [
                    "mother",
                    "father",
                    "other"
                ]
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

        with col3:

            romantic = st.selectbox(
                "Romantic Relationship",
                ["yes", "no"]
            )

            famrel = st.selectbox(
                "Family Relationship Quality",
                [1, 2, 3, 4, 5]
            )

            freetime = st.selectbox(
                "Free Time After School",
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
                "Current Health Status",
                [1, 2, 3, 4, 5]
            )

            absences = st.number_input(
                "Number of Absences",
                min_value=0,
                max_value=100,
                value=0
            )

            G1 = st.number_input(
                "First Period Grade (G1)",
                min_value=0,
                max_value=20,
                value=10
            )

            G2 = st.number_input(
                "Second Period Grade (G2)",
                min_value=0,
                max_value=20,
                value=10
            )

        st.divider()

        submitted = st.form_submit_button(
            "Predict Student Performance",
            use_container_width=True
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

            st.divider()

            st.markdown("### Prediction Result")

            result_col1, result_col2 = st.columns(2)

            with result_col1:

                st.metric(
                    "Predicted Final Grade",
                    f"{predicted_grade:.2f} / 20"
                )

            with result_col2:

                if predicted_grade >= 10:

                    st.success(
                        "The predicted grade is at or above "
                        "the passing threshold."
                    )

                else:

                    # Subtle grey text on the light background

                    st.markdown(
                        "<p style='color: #667085 !important; "
                        "font-weight: 500;'>"
                        "The predicted grade is below the passing threshold."
                        "</p>",
                        unsafe_allow_html=True
                    )

            st.caption(
                "This estimate is generated by a Random Forest model. "
                "Its reliability depends on the training data and may "
                "not generalize to students from different education systems."
            )

        except Exception as error:

            st.error(
                f"Prediction failed: {error}"
            )


# ==================================================
# 16. FOOTER
# ==================================================

st.divider()

st.caption(
    "Student Success AI | Academic Intelligence Platform"
)
