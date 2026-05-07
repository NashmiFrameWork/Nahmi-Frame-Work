import marshal

with open(input('enter your fill: '),'r',encoding="utf-8") as file :
    x = file.read()

y = marshal.dumps(compile(x,"<string>","exec"))

with open("new.py","wb") as file:
    file.write(y)

    print("done")