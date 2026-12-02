import matplotlib.pyplot as plt

#function about average study duration by subject
def average_study_duration_by_subject(df):
    avg_duration = df.groupby("subject")["duration_minutes"].mean()
    plt.bar(avg_duration.index, avg_duration.values)
    plt.xlabel("Subject")
    plt.ylabel("Average Duration (minutes)")
    plt.title("Average Study duration by Subject")
    plt.tight_layout()
    plt.show()


#function about average distraction by location
def average_distraction_location_call(df):
    average_distraction_location = df.groupby("location")["distractions_number"].mean()
    plt.bar(average_distraction_location.index, average_distraction_location.values)
    plt.xlabel("Location")
    plt.ylabel("Average Distractions")
    plt.title("Average Distractions by Location")
    plt.tight_layout()
    plt.show()

#function about duration vs distractions
def duration_vs_distractions(df):
    plt.scatter(df["duration_minutes"], df["distractions_number"])
    plt.xlabel("Duration (minutes)")
    plt.ylabel("Number of Distractions")
    plt.title("Duration vs Distractions")
    plt.tight_layout()
    plt.show()

#function about sessions by subject
def sesions_by_subject(df):
    sesions = df["subject"].value_counts()
    plt.bar(sesions.index, sesions.values)
    plt.xlabel("Subject")
    plt.ylabel("Number of Sessions")
    plt.title("Number of Study Sessions by Subject")
    plt.tight_layout()
    plt.show()

#function about sessions by subject
def sessions_by_subject(df):
    sessions = df["subject"].value_counts()
    plt.bar(sessions.index, sessions.values)
    plt.xlabel("Subject")
    plt.ylabel("Number of Sessions")
    plt.title("Number of Study Sessions by Subject")
    plt.tight_layout()
    plt.show()