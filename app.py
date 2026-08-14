import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# PAGE CONFIGURATION
# ==========================================
st.set_page_config(
    page_title="EduPro Predictive Modeling",
    page_icon="📊",
    layout="wide"
)

# ==========================================
# TITLE
# ==========================================
st.title("📊 EduPro Course Demand and Revenue Forecasting")
st.write(
    "Predictive Modeling for Course Demand and Revenue Forecasting using Machine Learning"
)

st.divider()


# ==========================================
# LOAD DATA
# ==========================================
@st.cache_data
def load_data():
    return pd.read_excel(
        "EduPro Online Platform.xlsx",
        sheet_name="Courses"
    )

try:
    df = load_data()

    st.success("Dataset loaded successfully!")

    # ==========================================
    # DATASET OVERVIEW
    # ==========================================
    st.header("Dataset Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Courses", len(df))

    with col2:
        st.metric("Total Records", len(df))

    with col3:
        st.metric("Total Columns", len(df.columns))

    st.subheader("Dataset Preview")
    st.dataframe(df.head(10), use_container_width=True)

    # ==========================================
    # COURSE CATEGORY ANALYSIS
    # ==========================================
    st.header("Course Category Analysis")

    if "CourseCategory" in df.columns:
        category_counts = df["CourseCategory"].value_counts()

        fig, ax = plt.subplots(figsize=(10, 5))
        ax.bar(category_counts.index, category_counts.values)
        ax.set_xlabel("Course Category")
        ax.set_ylabel("Number of Courses")
        ax.set_title("Number of Courses by Category")
        plt.xticks(rotation=45)

        st.pyplot(fig)

    # ==========================================
    # COURSE TYPE ANALYSIS
    # ==========================================
    st.header("Course Type Analysis")

    if "CourseType" in df.columns:
        type_counts = df["CourseType"].value_counts()
        st.bar_chart(type_counts)

    # ==========================================
    # COURSE PRICE ANALYSIS
    # ==========================================
    st.header("Course Price Analysis")

    if "CoursePrice" in df.columns:
        st.write(df["CoursePrice"].describe())

        fig, ax = plt.subplots(figsize=(8, 5))
        ax.hist(df["CoursePrice"].dropna(), bins=15)
        ax.set_xlabel("Course Price")
        ax.set_ylabel("Frequency")
        ax.set_title("Course Price Distribution")

        st.pyplot(fig)

    # ==========================================
    # COURSE RATING ANALYSIS
    # ==========================================
    st.header("Course Rating Analysis")

    if "CourseRating" in df.columns:
        avg_rating = df["CourseRating"].mean()

        st.metric(
            "Average Course Rating",
            f"{avg_rating:.2f}"
        )

        rating_data = (
            df[["CourseName", "CourseRating"]]
            .head(15)
            .set_index("CourseName")
        )

        st.bar_chart(rating_data)

    # ==========================================
    # MACHINE LEARNING RESULTS
    # ==========================================
    st.header("Machine Learning Model Results")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Demand Prediction")
        st.metric("Best Model", "Tuned Random Forest")
        st.metric("MAE", "5.63")
        st.metric("RMSE", "7.18")
        st.metric("R² Score", "-0.1848")

        st.info(
            "Course Duration was identified as the strongest "
            "predictor of future enrollment demand."
        )

    with col2:
        st.subheader("Revenue Prediction")
        st.metric("Best Model", "Tuned Gradient Boosting")
        st.metric("MAE", "₹1,545.91")
        st.metric("RMSE", "₹1,861.44")
        st.metric("R² Score", "0.9207")

        st.success(
            "Course Price and Historical Revenue were identified "
            "as the strongest drivers of future revenue."
        )

    # ==========================================
    # BUSINESS INSIGHTS
    # ==========================================
    st.header("Key Business Insights")

    st.markdown("""
    - Course duration and course rating are important factors for future enrollment demand.
    - Historical enrollments contribute to demand prediction.
    - Course price and historical revenue are the strongest drivers of future revenue.
    - The revenue model achieved strong predictive performance with an R² score of 0.9207.
    - High-potential courses include Python Basics, Business Strategy, Computer Vision, Data Encryption, and Deep Learning.
    """)

except Exception as e:
    st.error(f"Error loading project data: {e}")
