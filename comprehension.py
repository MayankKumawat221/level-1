'''
Comprehension

1.) List comprehension
2.) Dictionary Comprehension
3.) sets Comprehension
4.) Generator Comprehension
'''
# without LIST COMPREHENSION

list1=[1,32,4,5,45,4,4,3,3,3,5,6,3,5,6,343,343,5,4]
divide_by_3=[]

for item in list1:
    if item%3==0:
        divide_by_3.append(item)

print(divide_by_3)

# with list comprehension

print("Using list comprehension", [item for item in list1 if item%3==0])


# DICTIONARY COMPREHENSION

dict1 ={'a':45,'b':65,'A':5}

print({k.lower():dict1.get(k.lower(),0)+dict1.get(k.upper(),0) for k in dict1.keys()})
print({k.upper():dict1.get(k.lower(),0)+dict1.get(k.upper(),0) for k in dict1.keys()})


# SET COMPREHENSION

squared ={x**2 for x in [1,2,3,4,4,4,5,5,5,5,6,6]}
print(squared)


# GENERATOR COMPREHENSION

gen = [i for i in range(56)]
print(gen)

print([items for items in gen if items%5==0])

print({x for x in [1,2,3,4,4,4,5,5,5,5,6,6]})