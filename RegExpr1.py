#RegExpr1.py
import re
gd="Python is an Oop lang.Python is also functional lang." #Gd==given data
sp="Python" #sp===Search pattern
lst=re.findall(sp,gd)
print(lst,type(lst))
print(len(lst))