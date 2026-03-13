#RegExpr3.py
import re
gd="Python is an Oop lang.Python is also functional lang." #Gd==given data
sp="an" #sp===Search pattern
x=re.finditer(sp,gd) #Here x is an object of collable_iterator
for k in x: #Here k is match class type
    print("\t Start Index:{} \t End Index:{} \t Value:{}".format(k.start(),k.end(),k.group()))