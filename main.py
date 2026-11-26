import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv("data/data.csv")


plt.bar(df["subject"], df["duration_minutes"])
plt.xlabel("Subject")
plt.ylabel("Duration (minutes)")
plt.title("Study duration")
plt.show()