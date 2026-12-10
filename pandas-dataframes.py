import pandas as pd
data=pd.DataFrame({
    "Names":["Anu","Riya","Sneha","Priya","Renu","Raju","Kumar"],
    "Marks":[60,90,85,100,96,76,90],
    "Attendance":[70,90,80,60,75,65,98]
    })
print(data)
print("Head")
print(data.head())
print("Tail")
print(data.tail())
print("Shape")
print(data.shape)
print("Colums")
print(data.columns)
print("Info")
print(data.info())
print("Describe")
print(data.describe())
print("isnull")
print(data.isnull())
print(data.dropna())
print("Sorting the Data")
print(data.sort_values(by="Marks"))
