import pandas as pd
df = pd.DataFrame({
    "rollno":[101,102,103,104,105],
    "name":["a","b","c","d","e"],
    "dept":["IT","CSE","AIML","AIML","IT"],
    "mark":[60,35,43,56,78],
    "DOB":pd.to_datetime(["2002-12-06", "2001-08-25", "2005-12-06", "2002-07-25", "2003-07-23"])
})
print(df)
print("\n")
# for print sample 5 records at top
print(df.head(3))
print("\n")
#for print sample 5 records at tail
print(df.tail(3))
print("\n")
#single column print
print(df["rollno"])
print("\n")
#multiple column print
print(df[["rollno","name","dept"]])
print("\n")
#add an column in dataframe
df["status"]=["Pass","Fail","Pass","Fail","Pass"]
print(df)
print("\n")
df["birthyear"]=df["DOB"].dt.year
print(df)
print("\n")
df["birthmonth"]=df["DOB"].dt.month
print(df)
print("\n")
df["birthdate"]=df["DOB"].dt.day
print(df)
print("\n")
#filter by row based on condition
f1=df[df["dept"]=="AIML"]
print(f1)
print("\n")
#exercise: filter the records based on mark>=45
f2=df[df["mark"]>=45]
print(f2)
print("\n")
#filter the records based on multiple conditions
f3=df[(df["dept"]=="AIML") & (df["mark"]>=45)]
print(f3)
print("\n")

