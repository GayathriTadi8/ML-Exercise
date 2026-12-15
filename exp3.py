import pandas as pd
df = pd.read_csv("mydata.csv")
print(df)
# to print column names
print(df.columns)
#to print shape of the dataset
print(df.shape)
#to display datatype of each column
print(df.dtypes)
f1=df[df["dept"]=="AIML"]
print(f1)
#to create seperate file based on required conditions
f1.to_csv("aiml_dept.csv",index=False)
