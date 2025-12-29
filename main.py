import pandas as pd
import matplotlib.pyplot as plt
import io

# Load data
csv_data = """Date,Country,Confirmed,Recovered,Deaths
2020-03-01,India,3,0,0
2020-04-01,India,1635,150,38
2020-05-01,India,35043,8889,1147
2020-06-01,India,198706,95527,5598
2020-07-01,India,585493,347978,17400
2020-08-01,India,1695988,1094374,36611
"""
data = pd.read_csv(io.StringIO(csv_data))

# Show data
print("COVID-19 Data:\n")
print(data)

# Total cases
total_confirmed = data['Confirmed'].sum()
total_recovered = data['Recovered'].sum()
total_deaths = data['Deaths'].sum()

print("\nTotal Confirmed Cases:", total_confirmed)
print("Total Recovered Cases:", total_recovered)
print("Total Deaths:", total_deaths)

# Plot Confirmed Cases over time
plt.figure()
plt.plot(data['Date'], data['Confirmed'])
plt.xlabel("Date")
plt.ylabel("Confirmed Cases")
plt.title("COVID-19 Confirmed Cases in India")
plt.xticks(rotation=45)
plt.show()

# Plot Deaths
plt.figure()
plt.plot(data['Date'], data['Deaths'])
plt.xlabel("Date")
plt.ylabel("Deaths")
plt.title("COVID-19 Deaths in India")
plt.xticks(rotation=45)
plt.show()