

'''x=input("enter username:")
y=input("enter password:")
 
if  x=="sssdp" and y=="sairam":
     print("login successful!")
     print("welcome to python application.")
else:
     print("invalid username or password!")'''
	 
	
'''units=int(input("enter units:"))
if units<100:
	print("low")
elif  units<300:
	print("medium")
elif units<500:
	print("high")
else:
	print("very high")'''
	
	
x=int(input("enter account bal:"))
y=int(input("enter withdraw amount:"))
if y>0:
	if y<=x:
	   x=x-y
	   print("withdraw successful!")
	   print("remaining balance:", x)
     
	else:
	    print("insufficient bal!!")
else:
  print("amount invalid")