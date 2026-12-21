a =  open("auth_sample1.log","r")
b =  a.read()
count = 0 
for i in b.splitlines():
  if "Failed password " in i:
    count = count + 1
if count > 0:
  print("failed loggin attempt",count)
else :
    print("login is accepted")
