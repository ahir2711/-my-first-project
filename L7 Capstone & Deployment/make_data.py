import pandas as pd
import numpy as np

np.random.seed(42)
n = 500

df = pd.DataFrame({
    "category": np.random.choice(["Garbage","Road","Water","Drainage","Streetlight"], n),
    "area": np.random.choice(["Varachha","Adajan","Udhna","Katargam","Vesu"], n),
    "month": np.random.randint(1, 13, n),
    "days_pending": np.random.randint(0, 30, n)
})

df["priority"] = df["days_pending"].apply(
    lambda x: "High" if x >= 10 else "Medium" if x >= 5 else "Low"
)

df.to_csv("complaints.csv", index=False)
print("Created complaints.csv", df.shape)