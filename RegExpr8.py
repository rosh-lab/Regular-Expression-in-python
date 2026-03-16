#RegExpr8.py
#Program for searching for all except Upper case Alphabets
import re
print("*"*50)
matdet=re.finditer("[^A-Z]","abKp5Dw&8cLq@PXzU6!amS")
for mat in matdet:
    print("\t Start Index:{} \t End Index:{} \t Value:{}".format(mat.start(),mat.end(),mat.group()))
print("*"*50)