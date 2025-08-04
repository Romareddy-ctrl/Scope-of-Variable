#Scope of Variables

#Local Scope
def myfunc():
  x = 300
  print(x)

myfunc()


#Function inside function
def myfunc():
  x = 300
  def myinnerfunc():
    print(x)
  myinnerfunc()

myfunc()


#Global scope
x = 300

def myfunc():
  print(x)

myfunc()

print(x)



#Naming Variables
x = 300

def myfunc():
  x = 200
  print(x)

myfunc()

print(x)



#Global keyword
def myfunc():
  global x
  x = 300

myfunc()

print(x)


#Nonlocal keyword 
def myfunc1():
  x = "Jane"
  def myfunc2():
    nonlocal x
    x = "hello"
  myfunc2()
  return x

print(myfunc1())

