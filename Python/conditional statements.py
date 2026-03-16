'''
decision making statements
if
else
elif
nested if
'''
'''
syntax:
if condition:
    statements
else:
    statements
'''
if True:
    print("nenu if")
elif True:
    print("nenu elif")
else:
    print("nenu else")

if True:
    print("outer if")
    if True:
        print("inner if")
    else:
        print("inner else")
else:
    print("outer else")

age=18
if age>18:
    print("you can vote")
elif age==18:
    print("you can vote buddy")
else:
    print("wait")