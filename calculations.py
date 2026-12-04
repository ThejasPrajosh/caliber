import pandas as pd
uploaded = "caliber-sample.csv"

df = pd.read_csv(uploaded,index_col='S.No')  

col_names = {}
for i in df.keys():
    if i != 'Name':
        print(i)
        col_names[i] = int(input("Enter score:"))

df = df.replace("yes",1)
df = df.replace("no",0)


result = {}

for i in df.values:
    res = 0
    for j in range(1, len(i)):
        column_name = df.columns[j]
        score = col_names[column_name]
        res += score * i[j]

    result[i[0]] = res

result = dict(sorted(result.items(), key=lambda x: x[1], reverse=True))

for i in result.items():
    print(i)

