v=[1,34,45,76,3,'kiran']
print(v)
print(v[-1])
print(v[0:4:2])
'''
append
extend
count
insert
pop
remove
index
'''
v=[1,34,45,76,3,'kiran']
v.append('python')
print(v)

v=[1,34,45,76,3,'kiran']
v.extend([12,34,555,63,45])
print(v)

v=[1,34,45,1,76,3,'kiran']
print(v.count(1))

v=[1,34,45,76,3,'kiran']
v.remove(34)
print(v)

v=[1,34,45,76,3,'kiran']
v.pop(3)
print(v)

v=[1,34,45,76,3,'kiran']
print(v.index(45))

v=[1,34,45,76,3,'kiran']
v.insert(0,'xyz')
print(v)

for i in [1,34,45,76,3,'kiran']:
    print(i)