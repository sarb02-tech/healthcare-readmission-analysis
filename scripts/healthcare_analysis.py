# ----------------------------
# Healthcare Readmission Analysis
# ----------------------------

# 1. Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 2. Load Dataset
df = pd.read_csv("../data/diabetic_data.csv", na_values=["?"])

# 3. Data Cleaning
df["race"] = df["race"].fillna("Unknown")
df["weight"] = df["weight"].fillna("Unknown")
df["payer_code"] = df["payer_code"].fillna("Unknown")
df["medical_specialty"] = df["medical_specialty"].fillna("Unknown")

df["diag_1"] = df["diag_1"].fillna("Unknown")
df["diag_2"] = df["diag_2"].fillna("Unknown")
df["diag_3"] = df["diag_3"].fillna("Unknown")
df["max_glu_serum"] = df["max_glu_serum"].fillna("Not Tested")
df["A1Cresult"] = df["A1Cresult"].fillna("Not Tested")

# 4. Convert 'readmitted' to numeric
df['readmitted_num'] = df['readmitted'].map({'NO':0, '>30':1, '<30':2})

# 5. Numerical Correlation
numeric_df = df.select_dtypes(include=['int64','float64'])
corr_matrix = numeric_df.corr()
print("Numerical Correlation with readmission:")
print(corr_matrix['readmitted_num'].sort_values(ascending=False))

# 6. Categorical Analysis
print("\nGender vs Readmission %")
print(pd.crosstab(df['gender'], df['readmitted'], normalize='index')*100)

print("\nAge group vs Readmission %")
print(pd.crosstab(df['age'], df['readmitted'], normalize='index')*100)

print("\nRace vs Readmission %")
print(pd.crosstab(df['race'], df['readmitted'], normalize='index')*100)

# 7. Visualizations
plt.figure(figsize=(8,5))
sns.boxplot(data=df, x='readmitted', y='time_in_hospital', palette='Set2')
plt.title("Hospital Stay vs Readmission")
plt.savefig("../reports/time_in_hospital_vs_readmission.png")
plt.close()

plt.figure(figsize=(8,5))
sns.boxplot(data=df, x='readmitted', y='num_medications', palette='Set3')
plt.title("Number of Medications vs Readmission")
plt.savefig("../reports/num_medications_vs_readmission.png")
plt.close()

plt.figure(figsize=(10,8))
sns.heatmap(numeric_df.corr(), annot=True, cmap='coolwarm')
plt.title("Correlation Heatmap of Numerical Features")
plt.savefig("../reports/correlation_heatmap.png")
plt.close()
