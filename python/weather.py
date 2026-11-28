from pathlib import Path
from threading import Condition

#Importing datasets

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


data_file = Path(__file__).with_name("weather.csv")
weather = pd.read_csv(data_file)
weather["date"] = pd.to_datetime(weather["date"])

print("Weather Dataset")
print(weather.to_string(index=False))
print("\nDataset shape:", weather.shape)

#Printing original data

weather['date'] = pd.to_datetime(weather['date'])
print("************ Original Data ******************")
print(weather.head())
print(weather.info())
print(weather.describe())


#Filling missing columns
weather.fillna({
    'precipitation':0,
    'humidity':weather['humidity'].mean(),
    'windspeed':weather['windspeed'].mean()
},inplace=True)


# Adding new columns
weather['month'] = weather['date'].dt.month
weather['day'] = weather['date'].dt.day

#Average temperature and humidity
average_temp = weather['temperature'].mean()
average_humd = weather['humidity'].mean()
print("Average Temperature is : ",average_temp,"C")
print("Average humidity is : ",average_humd,"%")

condition_count = weather['condition'].value_counts()
print("----------- Condition Frequencies -----------------")
print(condition_count)

# data visualizations
plt.figure(figsize=(10,5))
plt.plot(weather['date'],weather['temperature'], marker='+',color='green',linestyle='dashdot')
plt.title("Daily temperature Trend")
plt.xlabel("Date")
plt.ylabel("Temperature(C))")
plt.xticks(rotation = 45)
plt.tight_layout()
plt.show()

plt.figure(figsize=(10,5))
plt.plot(weather['date'],weather['humidity'], marker='D',color='pink')
plt.title("Daily humidity Trend")
plt.xlabel("Date")
plt.ylabel("Humidity(%)")
plt.xticks(rotation = 45)
plt.tight_layout()
plt.show()

plt.figure(figsize=(7,5))
sns.countplot(x='condition',data=weather)
plt.title("Weather condition frequency")
plt.xlabel("Condition")
plt.ylabel("Count")
plt.xticks(rotation = 45)
plt.tight_layout()
plt.show()

plt.figure(figsize=(7,5))
plt.scatter(weather['humidity'],weather['temperature'], marker='+',color='green',linestyle='dashdot')
plt.title("Temperature Vs humidity")
plt.xlabel("Temperature(C)")
plt.ylabel("Humidity(%)")
plt.xticks(rotation = 45)
plt.tight_layout()
plt.show()

plt.figure(figsize=(7,5))
sns.heatmap(weather[['temperature','humidity','windspeed','precipitation']].corr(),annot=True,cmap='viridis')
plt.title("Temperature Vs humidity")
plt.xticks(rotation = 45)
plt.tight_layout()
plt.show()
