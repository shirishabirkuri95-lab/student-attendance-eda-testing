import pandas as pd
import time

start = time.time()

# 60,000 records - Messy Dataset Create
df = pd.DataFrame({
    "student_id": range(1, 60001),
    "name": ["Student"] * 60000,
    "status": (["Present", "Absent", "Late", None] * 15000),
    "marks": ([90, 75, None, 60] * 15000)
})

print(f"Before Cleaning: {df.shape}")
print(f"Nulls:\n{df.isnull().sum()}")

# Cleaning - Nulls Handle
df = df.dropna(subset=["status"])
df["marks"] = df["marks"].fillna(df["marks"].mean())

# Group By Analytics
result = df.groupby("status")["marks"].mean()
print(f"\nGroup By - Avg Marks:\n{result}")

print(f"\nTotal Records After Cleaning: {len(df)}")
print(f"Time Taken: {time.time() - start:.2f} sec")
