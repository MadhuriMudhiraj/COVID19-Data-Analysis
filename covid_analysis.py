import pandas as pd
import matplotlib.pyplot as plt
import os
os.makedirs("charts",exist_ok=True)
df=pd.read_csv("covid_19_clean_complete.csv")
print("Dataset Shape:",df.shape)
print("\nColumns:")
print(df.columns)
df['Date']=pd.to_datetime(df['Date'])
latest_date=df['Date'].max()
latest=df[df['Date'] == latest_date]
top10_cases=latest.sort_values(
    by='Confirmed',
    ascending=False
).head(10)
print("\nTop 10 Countries by Confirmed Cases")
print(top10_cases[['Country/Region','Confirmed']])
plt.figure(figsize=(12,6))
plt.bar(top10_cases['Country/Region'],
        top10_cases['Confirmed'])
plt.xticks(rotation=45)
plt.title("Top 10 Countries by Confirmed COVID-19 Cases")
plt.ylabel("Confirmed Cases")
plt.tight_layout()
plt.savefig("charts/top10_cases.png")
plt.show()
top10_deaths=latest.sort_values(
    by='Deaths',
    ascending=False
).head(10)
print("\nTop 10 Countries by Deaths")
print(top10_deaths[['Country/Region','Deaths']])
plt.figure(figsize=(12, 6))
plt.bar(top10_deaths['Country/Region'],
        top10_deaths['Deaths'])
plt.xticks(rotation=45)
plt.title("Top 10 Countries by COVID-19 Deaths")
plt.ylabel("Deaths")
plt.tight_layout()
plt.savefig("charts/top10_deaths.png")
plt.show()
top10_recovered = latest.sort_values(
    by='Recovered',
    ascending=False
).head(10)
plt.figure(figsize=(12, 6))
plt.bar(top10_recovered['Country/Region'],
        top10_recovered['Recovered'])
plt.xticks(rotation=45)
plt.title("Top 10 Countries by Recoveries")
plt.ylabel("Recovered Cases")
plt.tight_layout()
plt.savefig("charts/top10_recovered.png")
plt.show()
print("\n========== Global Statistics ==========")
print("Total Confirmed Cases:",
      latest['Confirmed'].sum())
print("Total Deaths:",
      latest['Deaths'].sum())
print("Total Recovered:",
      latest['Recovered'].sum())
print("Total Active Cases:",
      latest['Active'].sum())
recovery_rate = (
    latest['Recovered'].sum()
    / latest['Confirmed'].sum()
) * 100
death_rate = (
    latest['Deaths'].sum()
    / latest['Confirmed'].sum()
)*100
print(f"\nGlobal Recovery Rate:{recovery_rate:.2f}%")
print(f"Global Death Rate:{death_rate:.2f}%")
print("\nAnalysis Completed Successfully!")