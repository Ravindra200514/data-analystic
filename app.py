import streamlit as st
import pandas as pd
import plotly.express as px
import os

st.set_page_config(page_title="EduPro Learner Analytics", layout="wide")

# ==========================================
# 1. DATA LOADING AND PREPARATION
# ==========================================
@st.cache_data
def load_data():
    if not os.path.exists('data/Users.csv'):
        st.error("Data files not found. Please run data_generator.py first.")
        return pd.DataFrame(), pd.DataFrame(), pd.DataFrame()
        
    users_df = pd.read_csv('data/Users.csv')
    courses_df = pd.read_csv('data/Courses.csv')
    transactions_df = pd.read_csv('data/Transactions.csv')
    
    # Merge datasets
    merged_df = transactions_df.merge(users_df, on='UserID', how='inner')
    merged_df = merged_df.merge(courses_df, on='CourseID', how='inner')
    
    # Categorize Age into Age Groups
    bins = [0, 17, 25, 35, 45, 100]
    labels = ['<18', '18-25', '26-35', '36-45', '45+']
    merged_df['Age Group'] = pd.cut(merged_df['Age'], bins=bins, labels=labels, right=True)
    
    return merged_df

df = load_data()

if df.empty:
    st.stop()

# ==========================================
# 2. SIDEBAR FILTERS
# ==========================================
st.sidebar.header("Filters")

selected_age = st.sidebar.multiselect(
    "Age Group",
    options=df['Age Group'].dropna().unique().tolist(),
    default=df['Age Group'].dropna().unique().tolist()
)

selected_gender = st.sidebar.multiselect(
    "Gender",
    options=df['Gender'].unique().tolist(),
    default=df['Gender'].unique().tolist()
)

selected_category = st.sidebar.multiselect(
    "Course Category",
    options=df['CourseCategory'].unique().tolist(),
    default=df['CourseCategory'].unique().tolist()
)

selected_level = st.sidebar.multiselect(
    "Course Level",
    options=df['CourseLevel'].unique().tolist(),
    default=df['CourseLevel'].unique().tolist()
)

# Apply filters
filtered_df = df[
    (df['Age Group'].isin(selected_age)) &
    (df['Gender'].isin(selected_gender)) &
    (df['CourseCategory'].isin(selected_category)) &
    (df['CourseLevel'].isin(selected_level))
]

# ==========================================
# 3. KPI DASHBOARD
# ==========================================
st.title("EduPro Learner Analytics Dashboard")
st.markdown("Descriptive intelligence on learner demographics and course enrollments.")

col1, col2, col3, col4 = st.columns(4)

total_enrollments = len(filtered_df)
unique_learners = filtered_df['UserID'].nunique()
most_popular_cat = filtered_df['CourseCategory'].mode()[0] if not filtered_df.empty else "N/A"
top_age_group = filtered_df['Age Group'].mode()[0] if not filtered_df.empty else "N/A"

col1.metric("Total Enrollments", f"{total_enrollments:,}")
col2.metric("Unique Learners", f"{unique_learners:,}")
col3.metric("Top Category", most_popular_cat)
col4.metric("Top Age Group", top_age_group)

st.divider()

# ==========================================
# 4. VISUALIZATIONS
# ==========================================

row1_col1, row1_col2 = st.columns(2)

with row1_col1:
    st.subheader("Enrollments by Age Group")
    age_dist = filtered_df.groupby('Age Group').size().reset_index(name='Enrollments')
    fig_age = px.bar(age_dist, x='Age Group', y='Enrollments', text='Enrollments', 
                     color='Age Group', color_discrete_sequence=px.colors.qualitative.Pastel)
    fig_age.update_traces(textposition='outside')
    fig_age.update_layout(showlegend=False)
    st.plotly_chart(fig_age, use_container_width=True)

with row1_col2:
    st.subheader("Gender Participation Ratio")
    gender_dist = filtered_df.groupby('Gender').size().reset_index(name='Enrollments')
    fig_gender = px.pie(gender_dist, names='Gender', values='Enrollments', hole=0.4,
                        color_discrete_sequence=px.colors.qualitative.Set2)
    st.plotly_chart(fig_gender, use_container_width=True)

row2_col1, row2_col2 = st.columns(2)

with row2_col1:
    st.subheader("Course Category Popularity")
    cat_dist = filtered_df.groupby('CourseCategory').size().reset_index(name='Enrollments').sort_values('Enrollments', ascending=True)
    fig_cat = px.bar(cat_dist, x='Enrollments', y='CourseCategory', orientation='h', 
                     color='Enrollments', color_continuous_scale='Blues')
    st.plotly_chart(fig_cat, use_container_width=True)

with row2_col2:
    st.subheader("Level Preference Distribution")
    level_dist = filtered_df.groupby('CourseLevel').size().reset_index(name='Enrollments')
    fig_level = px.treemap(level_dist, path=['CourseLevel'], values='Enrollments',
                           color='Enrollments', color_continuous_scale='Greens')
    st.plotly_chart(fig_level, use_container_width=True)

st.divider()

st.subheader("Demographics × Course Preference (Age vs Category)")
if not filtered_df.empty:
    pivot_df = pd.crosstab(filtered_df['Age Group'], filtered_df['CourseCategory'])
    fig_heatmap = px.imshow(pivot_df, text_auto=True, color_continuous_scale='Purp', aspect="auto")
    st.plotly_chart(fig_heatmap, use_container_width=True)
else:
    st.info("No data available for heatmap based on current filters.")

st.divider()

st.subheader("Gender vs Course Level")
if not filtered_df.empty:
    gender_lvl = filtered_df.groupby(['Gender', 'CourseLevel']).size().reset_index(name='Enrollments')
    fig_g_l = px.bar(gender_lvl, x='Gender', y='Enrollments', color='CourseLevel', barmode='group')
    st.plotly_chart(fig_g_l, use_container_width=True)
else:
    st.info("No data available based on current filters.")

