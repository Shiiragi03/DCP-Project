import charts
import df_conn

df = df_conn.read_data()

print(df.head())
print('\n\n')

print(df.info())
print('\n\n')

print(df.isnull().sum())
print('\n\n')

print(df.describe())
print('\n\n')

#Average study duration by subject
charts.average_study_duration_by_subject(df)

#Does location affect distractions?
charts.average_distraction_location_call(df)

#Are longer associeted with more distractions?
charts.duration_vs_distractions(df)