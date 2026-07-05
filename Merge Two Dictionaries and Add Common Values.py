

d1={"a":100,"b":200,"c":300,"d":400}
d2={"a":200,"b":100,"c":400,"d":300}
result=d1.copy()

for key,value in d1.items():
    result[key]=result.get(key,0)+value
print(result)