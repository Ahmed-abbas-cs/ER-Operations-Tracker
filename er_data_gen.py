import pandas as pd
import random
from datetime import datetime, timedelta
import numpy as np

# Define operational variables for an Emergency Room
triage_levels = ['Level 1: Resuscitation', 'Level 2: Emergent', 'Level 3: Urgent', 'Level 4: Less Urgent', 'Level 5: Non-Urgent']
departments = ['Cardiology', 'Orthopedics', 'General Surgery', 'Internal Medicine', 'Discharged']
shift_types = ['Morning (06-14)', 'Evening (14-22)', 'Night (22-06)']

data = []
start_date = datetime(2026, 5, 1) # Starting data from May 2026

# Generate 2000 patient records
for _ in range(2000):
    # Random arrival time within a 30-day window
    arrival_time = start_date + timedelta(days=random.randint(0, 30), hours=random.randint(0, 23), minutes=random.randint(0, 59))
    
    triage = random.choices(triage_levels, weights=[5, 10, 30, 40, 15], k=1)[0]
    
    # Wait time depends on triage level (Critical patients wait less)
    if 'Level 1' in triage or 'Level 2' in triage:
        wait_time_minutes = random.randint(0, 15)
    else:
        wait_time_minutes = random.randint(15, 120)
        
    seen_by_doctor = arrival_time + timedelta(minutes=wait_time_minutes)
    department = random.choices(departments, weights=[10, 20, 15, 25, 30], k=1)[0]
    
    # Determine shift based on arrival hour
    hour = arrival_time.hour
    if 6 <= hour < 14:
        shift = 'Morning (06-14)'
    elif 14 <= hour < 22:
        shift = 'Evening (14-22)'
    else:
        shift = 'Night (22-06)'

    data.append([arrival_time.strftime('%Y-%m-%d %H:%M'), triage, wait_time_minutes, department, shift])

# Create DataFrame and export
df = pd.DataFrame(data, columns=['Arrival Time', 'Triage Level', 'Wait Time (Min)', 'Final Department', 'Shift'])
df.to_csv('ER_Patient_Log.csv', index=False)
print("Hospital ER dataset generated successfully!")