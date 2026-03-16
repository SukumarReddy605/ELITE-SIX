b='python life'
a="python life"
v='''python life'''
print(type(b),type(a),type(v))
'''
lower
upper
starts with
ends with
replace
find 
index
count
remove prefix
remove suffix
split
strip
rstrip
lstrip
'''
pythonlife="please subscribe"
print(pythonlife.upper())

pythonlife="python language"
print(pythonlife.endswith("language"))
print(pythonlife.startswith("python"))

pythonlife="python language"
print(pythonlife.replace("language","programming"))

pythonlife="python language"
print(pythonlife.index("python"))
print(pythonlife.find("python"))

pythonlife="python language"
print(pythonlife.count("g"))
print(pythonlife.removeprefix("python"))
print(pythonlife.removesuffix("language"))

pythonlife="python language"
print(pythonlife.split())

pythonlife="    python language      "
print(pythonlife)
print(len(pythonlife))
v=pythonlife.strip()
print(len(v))
v=pythonlife.lstrip()
print(len(v))
v=pythonlife.rstrip()
print(len(v))