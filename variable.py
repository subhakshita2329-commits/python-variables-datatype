Python 3.11.4 (tags/v3.11.4:d2340ef, Jun  7 2023, 05:45:37) [MSC v.1934 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#variable
a=20
print(a)
20
b+40
Traceback (most recent call last):
  File "<pyshell#3>", line 1, in <module>
    b+40
NameError: name 'b' is not defined
b=40
print(b)
40
_x=200
print(_x)
200
a3=40
print(a3)
40
#string
name="hello"
print(name)
hello
python="name"
print(python)
name
#variable letter
a,b,c=100,100,100
print(a,b,c)
100 100 100
a=b=c=200
>>> print(a+b+c)
600
>>> a=20
>>> print(a)
20
>>> fname,lname="akshita","b"
>>> print(fname+lname)
akshitab
>>> print(fname+" "+lname)
akshita b
>>> f_name="akshu"
>>> print(f_name)
akshu
>>> #delete variable
>>> del(a)
>>> print(a)
Traceback (most recent call last):
  File "<pyshell#29>", line 1, in <module>
    print(a)
NameError: name 'a' is not defined. Did you mean: 'a3'?
>>> x=20
>>> print(x)
20
>>> del(x)
>>> y=50
>>> print(y)
50
>>> print(x)
Traceback (most recent call last):
  File "<pyshell#35>", line 1, in <module>
    print(x)
NameError: name 'x' is not defined. Did you mean: '_x'?
>>> del(x)
Traceback (most recent call last):
  File "<pyshell#36>", line 1, in <module>
    del(x)
NameError: name 'x' is not defined. Did you mean: '_x'?
>>> a=20
>>> print(a)
20
>>> del(a)
>>> print(a)
Traceback (most recent call last):
  File "<pyshell#40>", line 1, in <module>
    print(a)
NameError: name 'a' is not defined. Did you mean: 'a3'?
