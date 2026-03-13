#RegExpr2.py
import re
gd="Python is an Oop lang.Python is also functional lang." #Gd==given data
sp="Python" #sp===Search pattern
mat=re.search(sp,gd)
if(mat!=None):
    print("Search is successful") #HEre mat is an object of class <re.match>
    print("Start Value:",mat.start()) #0
    print("End Value:",mat.end()) #6
    print("Value=",mat.group()) #python
else:
    print("Search is Unsuccessful")