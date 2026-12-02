#file handling ---> used for file accessing and security
#write() (w)--> used to open file in write mode, the main diadv is the previous data will be araised when the new data is passed
'''a=open("massu.txt","w")
a.write("python full stack")
a.close()'''

'''a=open("massu.txt","w")
a.write("codegnan")
a.close()'''

#append() (a)---> to over come the write mode disadv the append mode is used it appends the new data to the previous data
'''a=open("massu.txt","a")
a.write("\tdata") # this write is used to write the text into the file 
a.close()'''

'''a=open("massu.txt","a")
b=int(input())
a.write(b) # error write arguments must be strings.files only accept the strings
a.close()'''

'''a=open("massu.txt","w")
b=input()
a.write(b)
a.close()'''

#creation of a new file
'''a=open("newfile.txt", "x")
a.write("New file created")
a.close()'''

#read and write mode (r+)---> File must already exist.
'''f = open("massu.txt", "r+")
#print(f.read())
f.write("\nNew content")
print(f.read())
f.close()'''

#write and read mode (w+) ---> Creates a file or erases existing content.
'''f = open("massu.txt", "w+")
f.write("Python")
print(f.read()) # it prints nothing becouse the cursor remains at the end of the data you just wrote.to overcome we have use seek(0)
f.close()'''

#append and read mode (a+)-->Append new data at the end of the existing file.Read data from the file.It does not delete the existing content.
'''f = open("massu.txt", "a+")
f.write("\nNew line")
print(f.read()) # it prints nothing becouse the cursor remains at the end of the data you just wrote. tp overcome we have use seek(0)
f.close()'''

#binary mode (b) -->Used for binary files such as images, PDFs, audio, etc.
'''f = open("data.bin", "wb") # wb== write binary
f.write(b"Hello")
#f.read()# it is an error must not use like this
f.close()

f = open("data.bin", "rb") # rb=readbinary
print(f.read())
f.close()'''

# text mode (t)--> it is an deafult mode same like r mode we can use "r" or "tr" both gives same output
'''a=open("massu.txt","tr")
print(a.read())
a.close()'''

#methods of file hanldings:

#readlines() ---> used to print the content in the file
#read()
#readline()
'''a=open("revathi.txt")
print(a)''' # error becouse the file doesnot exist

'''a=open("massu.txt")
#print(a.read()) # print the total data present in that file
#print(a.readline()) # prints only the first line
#print(a.read(10)) # prints only the upto the given charcters
#print(a.readlines())#prints all the data with \n for every new line and data is printed in list''' # have to only one method at a time

#write()
'''a=open("massu.txt","w")
a.write("python full stack")
a.close()'''

#writelines() # it appends the objects side by side
'''a=open("python.txt","w")
b=["venkat","sathwik","prasad","harsha","sriram"]
a.writelines("\n".join(b)) # to print the elements line by line
a.close()'''

#tell()---> Shows the current cursor position.
'''f = open("massu.txt", "r")
print(f.tell())#0
print(f.read(5))#pytho
print(f.tell())#5
f.close()'''

#seek()-->Moves the cursor.
'''f = open("massu.txt", "r")
print(f.read(5))#pytho
f.seek(0)# moves the cursor to starting position
print(f.read(5))#pytho
f.close()'''

#truncate()-->Removes content after a particular position.
'''f = open("massu.txt", "w+")
f.write("ABCDEFGHIJ")
f.seek(5) # moves the cursor to 5th position
f.truncate() # deletes all the elements after the cursor position
f.seek(0) # now the cursor moves to starting position
print(f.read())
f.close()'''

#close()---> Closes the file.
'''f = open("massu.txt", "r")
print(f.closed) # prints False
f.close()
print(f.closed)''' # prints True

#seekable()---> Checks whether the cursor can be moved.
'''f = open("massu.txt", "r")
print(f.seekable()) # prints true. the file must contain data 
f.close()'''

#writable()--> Checks whether writing is possible.
'''f = open("massu.txt", "w")
print(f.writable())#prints true
f.close()'''

'''f = open("massu.txt", "r")
print(f.writable()) # prints False
f.close()'''

#readable()--> Checks whether reading is possible.
'''f = open("massu.txt", "r")
print(f.readable()) # prints True
f.close()'''

'''f = open("massu.txt", "w")
print(f.readable()) # prints False
f.close()'''


#opening a file by its path
'''a=open("functions.py")
print(a.read())'''

'''a=open("C:\\Users\\masta\\Downloads\\sep22\\functions.py")
print(a.read())'''

#'''a=open(r"C:\Users\masta\Downloads\sep22\functions.py") 
#print(a.read())'''








