import matplotlib.pyplot as plt

def average_study_duration_by_subject(df):
    avg_duration = df.groupby("subject")["duration_minutes"].mean()
    plt.bar(avg_duration.index, avg_duration.values)
    plt.xlabel("Subject")
    plt.ylabel("Average Duration (minutes)")
    plt.title("Average Study duration by Subject")
    plt.tight_layout()
    plt.show()

def average_distraction_location_call(df):
    average_distraction_location = df.groupby("location")["distractions_number"].mean()
    plt.bar(average_distraction_location.index, average_distraction_location.values)
    plt.xlabel("Location")
    plt.ylabel("Average Distractions")
    plt.title("Average Distractions by Location")
    plt.tight_layout()
    plt.show()


def duration_vs_distractions(df):
    plt.scatter(df["duration_minutes"], df["distractions_number"])
    plt.xlabel("Duration (minutes)")
    plt.ylabel("Number of Distractions")
    plt.title("Duration vs Distractions")
    plt.tight_layout()
    plt.show()