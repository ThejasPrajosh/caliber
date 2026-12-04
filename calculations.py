import pandas as pd

def set_options(data):
    option_kv ={}
    for i in data.keys():
        if i != 'Name':
            option_kv[i] = 0
    return option_kv

def final_res(data,col_names):
    result = {}
    data = data.replace("yes",1).replace("no",0)
    for i in data.values:
        res = 0
        for j in range(1, len(i)):
            column_name = data.columns[j]
            score = col_names[column_name]
            res += score * i[j]
        result[i[0]] = res
    result = dict(sorted(result.items(), key=lambda x: x[1], reverse=True))
    return result


