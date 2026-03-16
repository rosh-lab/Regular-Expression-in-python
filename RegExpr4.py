#RegExpr4.py
import re
gd="abKp5Dw&8cLq@PXzU6!amS"
sp="[abc]" #Programmer defined character class
print("*"*50)
matdet=re.finditer(sp,gd)
for mat in matdet:
    print("\t Start Index:{} \t End Index:{} \t Value:{}".format(mat.start(),mat.end(),mat.group()))
print("*"*50)