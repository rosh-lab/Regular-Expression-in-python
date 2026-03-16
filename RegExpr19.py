#RegExpr19.py
#Program for searching lower case alphabets and digits only
import re
print("*"*50)
matdet=re.finditer("[a-z0-9]","abKp5Dw&8cLq@PXzU6!amS7")
for mat in matdet:
    print("\t Start Index:{} \t End Index:{} \t Value:{}".format(mat.start(),mat.end(),mat.group()))
print("*"*50)