#RegExpr13.py
#Program for searching all Alphabets(Upper+Lower) only
import re
print("*"*50)
matdet=re.finditer("[A-Za-z]","abKp5Dw&8cLq@PXzU6!amS7")
for mat in matdet:
    print("\t Start Index:{} \t End Index:{} \t Value:{}".format(mat.start(),mat.end(),mat.group()))
print("*"*50)