Python 3.10.0 (tags/v3.10.0:b494f59, Oct  4 2021, 19:00:18) [MSC v.1929 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
# Indexing
# positive Indexing
a="vijayawada"
a[9]
'a'
a[10]
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    a[10]
IndexError: string index out of range
a[0]
'v'
a[8]
'd'
a[0]+a[1]+a[2]+a[3]+a[4]+a[5]+
SyntaxError: invalid syntax
KeyboardInterrupt
a[0]+a[1]+a[2]+a[3]+a[4]+a[5]
'vijaya'

a="I am in class"
a[8]+a[9]+a[10]+a[11]+a[12]
'class'
a[2]+a[3]
'am'
a[5]+a[6]
'in'
a[1]
' '
a[4]
' '
a[6]
'n'
a[7]
' '
a[1]+a[4]+a[7]
'   '
a="vijayawada is a royal city"
a[17]+a[18]+a[19]+a[20]+a[21]
'oyal '
a[16]+a[17]+a[18]+a[19]+a[20]+a[21]
'royal '
a[23]+a[24]+a[25]+a[26]
Traceback (most recent call last):
  File "<pyshell#22>", line 1, in <module>
    a[23]+a[24]+a[25]+a[26]
IndexError: string index out of range
a[16]+a[17]+a[18]+a[19]+a[20]
'royal'
a[22]+a[23]+a[24]+a[25]
'city'
a[11]+[12]
Traceback (most recent call last):
  File "<pyshell#25>", line 1, in <module>
    a[11]+[12]
TypeError: can only concatenate str (not "list") to str
a[11]+a[12]
'is'


# Negative Indexing
a="Vizag is a city if destiny"
a[-15]+a[-14]+a[-13]+a[-12]
'city'
a[-26]+a[-25]+a[-24]+a[-23]+a[-22]
'Vizag'
a[-7]+a[-6]+a[-5]+
SyntaxError: invalid syntax
a[-7]+a[-6]+a[-5]+a[-4]+a[-3]+a[-2]+a[-1]
'destiny'
a="simpleis better than complex"
a[-19]+a[-18]+[-17]+[-16]+a[-15]+a[-14]
Traceback (most recent call last):
  File "<pyshell#36>", line 1, in <module>
    a[-19]+a[-18]+[-17]+[-16]+a[-15]+a[-14]
TypeError: can only concatenate str (not "list") to str
a[-19]+a[-18]+a[-17]+a[-16]+a[-15]+a[-14]
'better'
a[-7]+a[-6]+a[-5]+a[-4]+a[-3]+a[-2]+a[-1]
'complex'
a[-28]+a[-27]+a[-26]+a[-25]+a[-24]+a[-23]
'simple'


# Slicing
a="Codegnan"
a[0:4]
'Code'
a[4:8]
'gnan'
a[:4]
'Code'
a[4:]
'gnan'
a="work hard until you succeed"
a[11:16]
'ntil '
a[10:16]
'until '
a[6:10]
'ard '
a[5:10]
'hard '
a[0:4]
'work'
a[18:21]
'u s'
a[17:20]
'ou '
a[10:15]
'until'
a[5:9]
'hard'
a[0:4]
'work'
a[16:19]
'you'
a[21:28]
'ucceed'
a[20:28]
'succeed'
b="Time is very precious"
a[13:]
'il you succeed'
b[:13]
'Time is very '
b[13:]
'precious'
b[8:12]
'very'
b[:4]
'Time'

#Negative Slicing
a="I Love Python"
a[-11:-7]
'Love'
a[-6:-1]
'Pytho'
a[-6:0]
''
a[-6:]
'Python'
b="Today is Weekend"
b[-16:-11]
'Today'
a[-12:-9]
' Lo'
b[-12:-9]
'y i'
b[-10:-8]
'is'
b[-7:]
'Weekend'
b[-7:0:-1]
'W si yado'
b[-7:-2]
'Weeke'
b[-7:]
'Weekend'
b[::-1]
'dnekeeW si yadoT'
b[16:-11:-2]
'deeWs'
b[-16:-11:-2]
''
b[-16:-11:2]
'Tdy'


#Striding : Sytanx-->a[a:b:c]

a="data Science"
a[::]
'data Science'
a[::1]
'data Science'
a[::2]
'dt cec'
a="Machine Learning"
a[::4]
'MiLn'
a[::6]
'Men'
a[5::]
'ne Learning'
a[:9]
'Machine L'
a[::7]
'M n'
a[::2]
'McieLann'

a="Cloud Computing"
a[1:11:2]
'lu op'
a[2:14:4]
'oCu'
a[5:13:3]
' mt'
a[4:12:2]
'dCmu'

# Neagtive Striding
a="Python Course"
a[-1:-12:-2]
'ero ot'
a[-2:-12:-3]
'sont'
a[-2:-12:3]
''
a[8:4:2] #end should be grater than start
''
a[-10:-5:-2] # start should be less than end
''
a[::-1]
'esruoC nohtyP'
