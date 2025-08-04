a = [5, 10, 15, 20, 25]
b=[]
def li(list1,list2):
 list2.append(list1[0])
 list2.append(list1[-1])
li(a,b)
print(b)