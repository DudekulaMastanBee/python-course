Python 3.10.0 (tags/v3.10.0:b494f59, Oct  4 2021, 19:00:18) [MSC v.1929 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#dict{}
a=
SyntaxError: invalid syntax
a={"name":"massu","year":2026,"month":9}
print(a)
{'name': 'massu', 'year': 2026, 'month': 9}
type(a)
<class 'dict'>
b={"name","month","year"}
type(b)
<class 'set'>

#keys()
a.keys()
dict_keys(['name', 'year', 'month'])

#values()
a.values()
dict_values(['massu', 2026, 9])

#items()
a.items()
dict_items([('name', 'massu'), ('year', 2026), ('month', 9)])

a={"name":"massu","city":"vja"}
a["name"]
'massu'

#get()
a.get("name")
'massu'
a["massu"]
Traceback (most recent call last):
  File "<pyshell#22>", line 1, in <module>
    a["massu"]
KeyError: 'massu'
a[0]
Traceback (most recent call last):
  File "<pyshell#23>", line 1, in <module>
    a[0]
KeyError: 0

#pop()
a={"city":"vja","state":"ap","country":"india"}
a.pop()
Traceback (most recent call last):
  File "<pyshell#27>", line 1, in <module>
    a.pop()
TypeError: pop expected at least 1 argument, got 0
a.pop("state")
'ap'
a
{'city': 'vja', 'country': 'india'}

#popitem()
a.popitem()
('country', 'india')
a
{'city': 'vja'}

#update()
a={"course":"python","duration":100}
a
{'course': 'python', 'duration': 100}
a.update({"year":2026})
a
{'course': 'python', 'duration': 100, 'year': 2026}
a.update({"month":9},{"date":30})
Traceback (most recent call last):
  File "<pyshell#40>", line 1, in <module>
    a.update({"month":9},{"date":30})
TypeError: update expected at most 1 argument, got 2
a.update({"month":9,"date":30})
a
{'course': 'python', 'duration': 100, 'year': 2026, 'month': 9, 'date': 30}

#setdefault()
a={"date":30,"time":11}
a.setdefault("hour",11)
11
a
{'date': 30, 'time': 11, 'hour': 11}
a.setdefault(11,"hour")
'hour'
a.setdefault("hour",11,12)
Traceback (most recent call last):
  File "<pyshell#49>", line 1, in <module>
    a.setdefault("hour",11,12)
TypeError: setdefault expected at most 2 arguments, got 3
a
{'date': 30, 'time': 11, 'hour': 11, 11: 'hour'}

#copy()
a.copy()
{'date': 30, 'time': 11, 'hour': 11, 11: 'hour'}

#len()
a.len()
Traceback (most recent call last):
  File "<pyshell#56>", line 1, in <module>
    a.len()
AttributeError: 'dict' object has no attribute 'len'
len(a)
4
a.count("date")
Traceback (most recent call last):
  File "<pyshell#58>", line 1, in <module>
    a.count("date")
AttributeError: 'dict' object has no attribute 'count'
a.index("date")
Traceback (most recent call last):
  File "<pyshell#59>", line 1, in <module>
    a.index("date")
AttributeError: 'dict' object has no attribute 'index'
a.clear()
a
{}
a={"name":"massu","City":"vja","name":"massu")
SyntaxError: closing parenthesis ')' does not match opening parenthesis '{'
a={"name":"massu","City":"vja","name":"massu"}
a
{'name': 'massu', 'City': 'vja'}
a={"name":"massu","City":"vja","name":"mastanbee"}
a
{'name': 'mastanbee', 'City': 'vja'}
a={"name1":"massu","City":"vja","name2":"mastanbee"}
a
{'name1': 'massu', 'City': 'vja', 'name2': 'mastanbee'}

a={"idnos":10,20,30}
SyntaxError: ':' expected after dictionary key
a={"idnos":[10,20,30],"names":["massu","mastanbee"]}
print(a)
{'idnos': [10, 20, 30], 'names': ['massu', 'mastanbee']}
type(a)
<class 'dict'>
a.keys()
dict_keys(['idnos', 'names'])
a.vales()
Traceback (most recent call last):
  File "<pyshell#75>", line 1, in <module>
    a.vales()
AttributeError: 'dict' object has no attribute 'vales'. Did you mean: 'values'?
a.values()
dict_values([[10, 20, 30], ['massu', 'mastanbee']])
a.items()
dict_items([('idnos', [10, 20, 30]), ('names', ['massu', 'mastanbee'])])
type(a.items())
<class 'dict_items'>
