Python 3.11.4 (tags/v3.11.4:d2340ef, Jun  7 2023, 05:45:37) [MSC v.1934 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#int
a=10
type(a)
<class 'int'>
b=5.8
type(b)
<class 'float'>
c="python"
type(c)
<class 'str'>
d=4+7j
type(d)
<class 'complex'>
e=True
type(e)
<class 'bool'>
f=False
print(f)
False
e="true"
type(e)
<class 'str'>
#float
float(5)
5.0
float(5.8)
5.8
float("nice")
Traceback (most recent call last):
  File "<pyshell#18>", line 1, in <module>
    float("nice")
ValueError: could not convert string to float: 'nice'
>>> float(6+7j)
Traceback (most recent call last):
  File "<pyshell#19>", line 1, in <module>
    float(6+7j)
TypeError: float() argument must be a string or a real number, not 'complex'
>>> float(True)
1.0
>>> float(Flase)
Traceback (most recent call last):
  File "<pyshell#21>", line 1, in <module>
    float(Flase)
NameError: name 'Flase' is not defined. Did you mean: 'False'?
>>> float(False)
0.0
>>> #str
>>> srt(6)
Traceback (most recent call last):
  File "<pyshell#24>", line 1, in <module>
    srt(6)
NameError: name 'srt' is not defined. Did you mean: 'set'?
>>> str(6)
'6'
>>> str(4.8)
'4.8'
>>> str("python")
'python'
>>> str(6j+5)
'(5+6j)'
>>> str(True)
'True'
>>> str(False)
'False'
>>> #bool
>>> bool(5)
True
>>> bool(6.9)
True
>>> bool("akshi")
True
>>> bool(6j+7)
True
>>> bool(True)
True
>>> bool(False)
False
