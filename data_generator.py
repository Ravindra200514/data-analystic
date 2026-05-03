import pandas as pd
import numpy as np
import random
import os
from datetime import datetime, timedelta

def generate_data():
    np.random.seed(42)
    random.seed(42)

    # Ensure data directory exists
    os.makedirs('data', exist_ok=True)

    # 1. Generate Users Data
    num_users = 1000
    user_ids = [f'U{str(i).zfill(4)}' for i in range(1, num_users + 1)]
    first_names = ['John', 'Jane', 'Alex', 'Emily', 'Chris', 'Katie', 'Mike', 'Sarah', 'David', 'Laura']
    last_names = ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller', 'Davis', 'Rodriguez', 'Martinez']
    
    # Age distribution: skew towards 18-35
    ages = []
    for _ in range(num_users):
        r = random.random()
        if r < 0.05: ages.append(random.randint(14, 17))       # <18
        elif r < 0.40: ages.append(random.randint(18, 25))     # 18-25
        elif r < 0.75: ages.append(random.randint(26, 35))     # 26-35
        elif r < 0.90: ages.append(random.randint(36, 45))     # 36-45
        else: ages.append(random.randint(46, 65))              # 45+

    # Gender distribution
    genders = np.random.choice(['Male', 'Female', 'Non-Binary', 'Prefer not to say'], 
                               size=num_users, 
                               p=[0.45, 0.45, 0.05, 0.05])

    users_df = pd.DataFrame({
        'UserID': user_ids,
        'UserName': [f"{random.choice(first_names)} {random.choice(last_names)}" for _ in range(num_users)],
        'Age': ages,
        'Gender': genders
    })
    users_df.to_csv('data/Users.csv', index=False)

    # 2. Generate Courses Data
    course_categories = ['Data Science', 'Web Development', 'Business', 'Design', 'Marketing']
    course_types = ['Video Course', 'Interactive Text', 'Live Cohort']
    course_levels = ['Beginner', 'Intermediate', 'Advanced']

    num_courses = 50
    course_ids = [f'C{str(i).zfill(3)}' for i in range(1, num_courses + 1)]
    
    courses_df = pd.DataFrame({
        'CourseID': course_ids,
        'CourseName': [f"Course on {random.choice(['Python', 'JavaScript', 'Leadership', 'UX UI', 'SEO', 'Machine Learning'])} {i}" for i in range(num_courses)],
        'CourseCategory': np.random.choice(course_categories, size=num_courses),
        'CourseType': np.random.choice(course_types, size=num_courses, p=[0.6, 0.3, 0.1]),
        'CourseLevel': np.random.choice(course_levels, size=num_courses, p=[0.5, 0.3, 0.2])
    })
    courses_df.to_csv('data/Courses.csv', index=False)

    # 3. Generate Transactions Data
    num_transactions = 3500
    transaction_ids = [f'T{str(i).zfill(5)}' for i in range(1, num_transactions + 1)]
    
    # Introduce some logic: older people might prefer Business/Management, younger people Web Dev
    # Beginners take Beginner courses
    
    t_users = []
    t_courses = []
    t_dates = []
    
    start_date = datetime(2023, 1, 1)
    end_date = datetime(2024, 1, 1)
    
    for _ in range(num_transactions):
        u_idx = random.randint(0, num_users - 1)
        u_id = users_df.iloc[u_idx]['UserID']
        u_age = users_df.iloc[u_idx]['Age']
        
        # Course preference based on age
        c_df = courses_df.copy()
        if u_age < 25:
            # Prefer Web Dev & Data Science
            mask = c_df['CourseCategory'].isin(['Web Development', 'Data Science'])
            weights = np.where(mask, 3.0, 1.0)
        elif u_age > 35:
            # Prefer Business & Leadership
            mask = c_df['CourseCategory'].isin(['Business', 'Marketing'])
            weights = np.where(mask, 3.0, 1.0)
        else:
            weights = np.ones(len(c_df))
            
        weights = weights / weights.sum()
        c_id = np.random.choice(c_df['CourseID'], p=weights)
        
        t_users.append(u_id)
        t_courses.append(c_id)
        
        random_days = random.randint(0, (end_date - start_date).days)
        t_dates.append((start_date + timedelta(days=random_days)).strftime('%Y-%m-%d'))

    transactions_df = pd.DataFrame({
        'TransactionID': transaction_ids,
        'UserID': t_users,
        'CourseID': t_courses,
        'TransactionDate': t_dates
    })
    # Remove exact duplicates
    transactions_df = transactions_df.drop_duplicates(subset=['UserID', 'CourseID'])
    transactions_df.to_csv('data/Transactions.csv', index=False)
    
    print(f"Generated {len(users_df)} users, {len(courses_df)} courses, and {len(transactions_df)} unique enrollments.")

if __name__ == '__main__':
    generate_data()
