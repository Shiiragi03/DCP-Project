import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv("data/data.csv")

print(df.head())
print('\n\n')

print(df.info())
print('\n\n')

print(df.isnull().sum())
print('\n\n')

print(df.describe())
print('\n\n')

avg_duration = df.groupby("subject")["duration_minutes"].mean()
print(avg_duration)

plt.bar(avg_duration.index, avg_duration.values)
plt.xlabel("Subject")
plt.ylabel("Average Duration (minutes)")
plt.title("Average Study duration by Subject")
plt.tight_layout()
plt.show()


average_distraction_subject = df.groupby("subject")["distractions_number"].mean()
print(average_distraction_subject)

#Does location affect distractions?
average_distraction_location = df.groupby("location")["distractions_number"].mean()
print(average_distraction_location)
plt.bar(average_distraction_location.index, average_distraction_location.values)
plt.xlabel("Location")
plt.ylabel("Average Distractions")
plt.title("Average Distractions by Location")
plt.tight_layout()
plt.show()

#Are longer associeted with more distractions?
plt.scatter(df["duration_minutes"], df["distractions_number"])
plt.xlabel("Duration (minutes)")
plt.ylabel("Number of Distractions")
plt.title("Duration vs Distractions")
plt.tight_layout()
plt.show()