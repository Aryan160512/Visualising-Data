# Loc - Label Based Selection
# iLoc - Index Based Selection

import pandas as pd

data = {
    "Name": ["Amit", "Riya", "Karan", "Neha"],
    "Age": [20, 22, 21, 23],
    "Marks": [85, 90, 78, 88]
}

namesDF = pd.DataFrame(data, index = ['R1', 'R2', 'R3', 'R4'])
print(namesDF)
print('-' * 100)

#Loc Examples
print(namesDF.loc['R2'])
print('-' * 100)

print(namesDF.loc[:, 'Marks'])
print('-' * 100)
# : means 'all' due to slicing functions

print(namesDF.loc['R2':'R3', ('Name', 'Age')]) #In slicing, ending label is inclusive
print('-' * 100)

#iLoc Examples
print(namesDF.iloc[1])
print('-' * 100)

print(namesDF.iloc[:, 0])
print('-' * 100)

print(namesDF.iloc[0:3, 0:2]) # In slicing, ending index is exclusive
print('-' * 100)

dfTitanic = pd.read_csv('Titanic.csv')

#Getting Particular Column Count based on Condition
print(dfTitanic.loc[dfTitanic['Age'] > 30, 'Name'])
print('-' * 100)

#Editing & Saving Data Frame as CSV File
dfTitanic['Updated Fare'] = (dfTitanic.iloc[:, 7]) * 2
print(dfTitanic.head(10))

dfTitanic.to_csv('Updated Titanic.csv', index = False)
print('New CSV File Created')