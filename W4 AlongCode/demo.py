def add_one(num):
    print(f"num inside functions {num}")
    num+=1
    print(f"num inside functions after adding 1{num}")

var=1
print(f"var before calling function {var}")    
add_one(var)
print(f"var before calling function {var}")    