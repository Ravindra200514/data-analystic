# EduPro Learner Analytics Dashboard

This project provides a descriptive analytics dashboard for **EduPro**, an online learning platform. It analyzes learner demographics and course enrollment behaviors to deliver actionable insights for course development and marketing.

## Features
- **Data Generation**: Generates mock learner, course, and enrollment transaction data (`data_generator.py`).
- **Interactive Dashboard**: A Streamlit application (`app.py`) providing live analytics and data visualization.
- **Filtering**: Analyze data by Age Group, Gender, Course Category, and Course Level.
- **Visual Insights**: Includes enrollment distributions, course popularity heatmaps, and demographic breakdowns.

## Project Deliverables
- `research_paper.md`: In-depth Exploratory Data Analysis (EDA) and recommendations.
- `executive_summary.md`: High-level findings tailored for stakeholders.
- `app.py`: The core Streamlit application.
- `data_generator.py`: Script to generate the required datasets.

## How to Run

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Generate Data**:
   Ensure you run the data generator script to populate the `data/` directory.
   ```bash
   python data_generator.py
   ```

3. **Launch the Dashboard**:
   ```bash
   streamlit run app.py
   ```

## Technologies Used
- **Python** (Pandas, NumPy)
- **Streamlit** (Web framework)
- **Plotly** (Interactive visualizations)
