# #write a program to find a second highest number
#
#
# num=[1,2,4,5,3]
# x=num[0]
# y=[]
# for i in num:
#     for j in range(len(num)-1):
#         if num[j]>num[j+1]:
#             num[j],num[j+1]=num[j+1],num[j]
# print(num[-2])
#
#
# x=[]
# for i in range(200,801):
#     if i%2==0:
#         x.append(i)
# print(x)

# def cal():
#     a=100
#     print(a+b)
# b=300
# print(b,"global")
#
# cal()

# i=1
# x,y=0,1
# print(x)
# while i<=5:
#     print(y)
#     x,y=y,x+y
#     i+=1
# a=[8,1,2,7,3,6,5,4]
# for i in range(len(a)-1):
#     for j in range(len(a)-1):
#         if a[j]>a[j+1]:
#             a[j],a[j+1]=a[j+1],a[j]
# print(a)

# x=[4,1,2,3,5,8,7,6]
# for i in x:
#     for j in range(len(x)-1):
#         if x[j]>x[j+1]:
#             x[j],x[j+1]=x[j+1],x[j]
# print(x)

#data structures

# def lst():
#     arr=[1,2,3,0,'a']
#     arr.remove(0) #with item
#     arr.pop() #with index number and default is last element
#     print(arr)
# lst()


# def tp():
#     a=(1,2,3,5)
#     print(a.count(3))
#     print(a.index(1))
#     print(a[:])
#     print(dir(a))
#     print(hash(a))
#     print(len(a))
#     print()
# tp()

#def st():
    # sett={1,2,3,4,5,7,8,9,10,12,14,15}
    # sett2={1,2,4,5,6,7,8,9}
    # print(sett.union(sett2))
    # print(sett.intersection(sett2))
    # print(sett-sett2)
    # print(sett^sett2)
    # print(sett)
    # sett.pop()
    # print(sett)
    # sett.remove(2)
    # print(sett)
    # sett.add(85)
    # print(sett)
    # print(min(sett))
    # print(max(sett))
    # print(sum(sett))
    # print(dir(sett))
# st()

# def dict():
#     dic={1:'a',2:'b',3:'c',4:'d'}
#     print(dic.values())
#     print(dir(dic))
#     print(len(dic))
#     dic.pop(1) # we have to pass the key
#     dic.update({4:'chotu'})
#     print(dic)
#     dic.popitem() #will delete the latest added data
#     print(dic)
#     dict1=dic.copy()
#     print(dict1)
#     dic.setdefault(4,'chotu')
#     print(dic)
# dict()

# #stack follows last in first out
# def lst():
#     listt=[1,2,3,4,5]
#     listt.append(6)
#     listt.pop()
#     print(listt)
# lst()

#queue follows first in first out
# def q():
#     lst=[1,2,3,4,5,6]
#     if len(lst)==0:
#         print("queue should have some elements")
#     else:
#         lst.append(7)
#         lst.pop(0)
#         print(lst)aaz
# q()

# import array
# # Create an array of integers
# integer_array = array.array('i', [1, 2, 3, 4, 5])
# print(integer_array)
# print(type(integer_array))


#self is represent to current cunstructor object

# s=[]
# s.append(1)
# s.append(2)
# print(s)
# s.pop(0)
# #s.extend(1,[10,20,30,40])
# print(s)
#
# print(len(s))
# print(len(s)==0)


