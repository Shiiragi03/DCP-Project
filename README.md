# DCP-Project

## About the Project

Study Efficiency Lab is a Data Centric Programming project focused on tracking my personal study habits and exploring factors that may be related to study productivity.

I collect data about my study sessions, including:

When I start studying

Which subject I study

How long each session lasts

How many times I get distracted

Where I study


## Project questions

1. Do longer study sessions tend to have more distractions?
2. Does the subject I’m studying affect the length of time it takes to learn it and the number of distractions?
3. Does the place of study affect the number of distractions?

These questions may be changed or refined as the dataset grows.

## CSV Data Dictionary
### Columns 
- date - The date when study seesion took place 
- start_time - The time when I started 
- subject - The subject that i studied
- duration_minutes - The total duration of studies session
- distraction_number - The number of times I got distracted during the studies
- location - Place where i studied 

## Database Implementation
### The project uses SQLite as the database system.

The database contains one table:

study_sessions
Column
date
start_time
subject
duration_minutes
distractions_number
location
Data is loaded from a CSV file into SQLite using Python.

Files used for this:

dbase.py
data.csv
studydata.db
The database is automatically created when the application starts.


## Example of SQL

I have function called get_data in dbase.py file and it's making query to databse to load data into dataframe.

def get_data():
    conn = connect_data()
    df = pd.read_sql("SELECT * FROM study_sessions", conn)
    conn.close()
    return df

## Data Analysis
The project uses pandas for data analysis and matplotlib for visualisation.

The menu allows users to:

- View Average Study Duration by Subject
- View Average Distractions by Location
- View Duration vs Distractions
- View Number of Study Sessions by Subject
- View All Data

## Visualisations
### Average Study Duration by Subject
![average_study_duration_by_subject.png](images/average_study_duration_by_subject.png)

### Average Distractions by Location
![average_distractions_by_location.png](images/average_distractions_by_location.png)

### Duration vs Distractions
![duration_vs_distractions.png](images/duration_vs_distractions.png)

### View Number of Study Sessions by Subject
![average_distractions_by_location.png](images/sessions_by_subject.png)


## Findings
After analysing the collected data I found several interesting patterns:

- Some subjects required longer study sessions than others.
- Certain locations resulted in fewer distractions.
- Longer study sessions generally tended to have more distractions.
- Study behaviour varied depending on the day and subject.

## How to run
### Installation
pip install pandas matplotlib

### Run
python main.py