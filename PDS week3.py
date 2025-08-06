# -*- coding: utf-8 -*-
"""
Created on Fri Feb 14 08:09:05 2020

@author: user
"""
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
#os.chdir("C:/Users/user/Downloads/Python_ML_DL/PythonForDataScience") # Remark Forward slash should be used
data1=pd.read_csv("iris_data_sample.csv",index_col=0) #OK
#data2=pd.read_csv("iris_data_sample.csv",index_col=0,na_values=["??","###"]) #OK

#data=pd.read_csv("C:/Users/user/Downloads/Python_ML_DL/PythonForDataScience/iris_data_sample.csv") #OK

data_txt1=pd.read_table("iris_data_sample.txt",delimiter=' ')
#data_txt2=pd.read_csv("iris_data_sample.txt",delimiter=' ')
#data_txt3=pd.read_excel("iris_data_sample.xls")
cars_data=pd.read_csv('Toyota.csv',index_col=0,na_values=["??","????"])
cars_data1=cars_data.copy()
cars_data2=cars_data.copy()
missing=cars_data2[cars_data2.isnull().any(axis=1)]


#print(cars_data2.describe())
print(cars_data2['FuelType'].mode())

#print(cars_data.isnull().sum())
#print(cars_data.isna().sum())

#samp=cars_data.copy(deep=False)
#cars_data1=cars_data.copy(deep=True)
#print(cars_data1.columns)
#print(cars_data1.loc[:,'FuelType'])
#print(np.unique(cars_data['Doors']))
print(cars_data['Doors'])
print(np.unique(cars_data['Doors']))

cars_data['Doors'].replace('three',3,inplace=True)

cars_data['Doors'].replace('four',4,inplace=True)
cars_data['Doors'].replace('five',5,inplace=True)
cars_data['Doors']=cars_data['Doors'].astype('int64')

print(np.unique(cars_data['Doors']))
print(cars_data.isnull().sum())
cars_data1.insert(11,"Age_Converted",0)
cars_data1.columns
def c_converted(val):
    val_converted=val/12
    return val_converted
cars_data1["Age_Converted"]=c_converted(cars_data1['Age'])
cars_data1["Age_Converted"]=round(cars_data1["Age_Converted"],1)
#cars_data1.insert(11,"Km_per_month",0)
#def c_convert(val1,val2):
#    val_converted=val1/12
#    ratio=val2
#    print(val_converted,ratio)
#    return[val_converted,ratio]
#car_data1["Age_Converted"],cars_data1["Km_per_month"]= c_convert(cars_data1['Age'],cars_data1['KM'])
#print(cars_data1["Age_Converted"])
#print(cars_data1["Km_per_month"])
#print(c_convert(cars_data1['Age'],cars_data1['KM']))
#print(cars_data1.columns)
#print(cars_data.columns)

pd.crosstab(index=cars_data2['FuelType'],columns='count',dropna=True) #Ok
pd.crosstab(index=cars_data2['Automatic'],columns=cars_data['FuelType'],dropna=True) #Ok

plt.scatter(cars_data['Age'],cars_data['Price'],c='red')
#Bar Plots
counts=[979,120,12]
fuelType=('Petrol','Diesel','CNG')
index=np.arange(len(fuelType))
plt.bar(index,counts,color=['red','blue','cyan'])
plt.title('Bar Plot of fuel type')
plt.xlabel('Fuel Types')
plt.ylabel('Frequency')
plt.xticks(index,fuelType,rotation=90)
plt.show()
                         
