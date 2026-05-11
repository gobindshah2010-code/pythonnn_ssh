
# del
a = [1,2,3,3,6,9,"rat"]
del a[3]
print (a)

# remove
a = [1,2,3,3,6,9,"rat"]
a.remove (2)
print (a)

#pop
a = [1,2,3,3,6,9,"rat"]
result = a.pop(0) #it removes  the one selected and prints it
print (a)
#clear
a = [1,2,3,3,6,9,"rat"]
a.clear()
print (a)
#sort
a = ["goat","apple"]
a.sort()
print (a)

a = ["goat","apple"]
a.sort(reverse=True)
print (a)
#reverse
a = [3,4,5,6,6,7]
a.reverse()
print(a)
#count
a = [3,4,5,6,6,7]
a.count(6)
print (a)

a = [1,2,3,4,[5,6,7]]
print(a[4][1])

a = int(input("enter a number"))
b = int(input("enter a number"))
c = int(input("enter a number"))
d = int(input("enter a number"))
e = int(input("enter a number"))
lst = []
lst.append(a)
lst.append(b)
lst.append(c)
lst.append(d)
lst.append(e)
average = (lst[0]+lst[1]+lst[2]+lst[3]+lst[4])/len(lst)
print (average)
print(lst)


