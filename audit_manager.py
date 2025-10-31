import pandas as pd
from datetime import datetime
import matplotlib.pyplot as plt

def log_access(user_id, similarity, result):
    df = pd.DataFrame([[user_id, datetime.now(), similarity, result]],
                      columns=["user_id", "timestamp", "similarity", "result"])
    df.to_csv("data/logs.csv", mode="a", index=False, header=False)

def generate_report():
    df = pd.read_csv("data/logs.csv", names=["user_id", "timestamp", "similarity", "result"])
    summary = df["result"].value_counts()
    summary.plot(kind="bar", title="Authentications Results")
    plt.savefig("data/report.png")
    print("Generated Report in data/report.png")




