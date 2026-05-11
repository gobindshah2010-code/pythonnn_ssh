age = 19
country = "nepal"

if age > 18:
    if country == "nepal":
        print("eligible")
    else:
     print("under age")
else :
   print("invalid country")


gender = "m"
data = "male" if gender == "m" else "female"
print(data)
    
a = [1,2,3,4,5,6,7,8]
print(a)
print(type(a))
print(a[0])
print(a[-1])
print(len(a))

print (a[0:4])
print (a[:])
print (a[3:7])
print (a[2:11])

data = [1,"ketchup",False]
print (isinstance(data[1],str))

at = [2,"ur name",False,None]  
at[2] = "ur lie in april"
print (at)

#append
data = [1,"ketchup",False]
data.append(1.6)#can only add one at atime
print(data)
#insert
data = [1,"ketchup",False]
data.insert(1,"hello")
#extend
data = [1,"ketchup",False]
data.extend(data)
print (data)
#concat
c = data + a
print (c)






 

       

   
 