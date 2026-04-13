import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

np.random.seed(42)
n = 150

data = pd.DataFrame({
    "Household_ID": range(1, n+1),
    "Age_of_Household_Head": np.random.randint(25, 70, n),
    "Household_Income": np.random.randint(10000, 100000, n),
    "Education_Level": np.random.choice(["Primary", "Secondary", "Graduate", "Post-Grad"], n),
    "Family_Size": np.random.randint(1, 8, n),
    "Owns_House": np.random.choice(["Yes", "No"], n),
    "Urban_Rural": np.random.choice(["Urban", "Rural"], n)
})

print(data.dtypes)
print(data.head())

mean_income = data["Household_Income"].mean()
median_income = data["Household_Income"].median()
mode_income = data["Household_Income"].mode()[0]

print(mean_income, median_income, mode_income)

range_income = data["Household_Income"].max() - data["Household_Income"].min()
variance = data["Household_Income"].var()
std_dev = data["Household_Income"].std()
iqr = data["Household_Income"].quantile(0.75) - data["Household_Income"].quantile(0.25)

print(range_income, variance, std_dev, iqr)

skewness = data["Household_Income"].skew()
kurtosis = data["Household_Income"].kurt()

print(skewness, kurtosis)

plt.figure()
plt.hist(data["Household_Income"], bins=20)
plt.title("Income Distribution")
plt.xlabel("Income")
plt.ylabel("Frequency")
plt.show()

plt.figure()
sns.kdeplot(data["Household_Income"], fill=True)
plt.title("Income Density Curve")
plt.show()

plt.figure()
sns.boxplot(x="Education_Level", y="Family_Size", data=data)
plt.title("Family Size by Education Level")
plt.show()

plt.figure()
sns.scatterplot(x="Age_of_Household_Head", y="Household_Income", data=data)
plt.title("Age vs Income")
plt.show()

