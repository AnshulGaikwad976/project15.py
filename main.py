with open('codingal.txt', 'w')as file:
    file.write("hi iam a pingu and i am 1 years old")
    file.close()

    with open('codingal.txt', 'r')as file:
        data = file.readlines()
        print("words in this file are...")
        for line in data:
            word = line.split()
            print(word)
    file.close()        

    new_file = open('new_file.txt', 'x')
new_file.close()

import os
print("checking if my_file exists or not..")
if os.path.exists("my_file.txt"):
    os.remove("my_file.txt")
else:
    print("the file does not exist")

outputfile=open('updated.txt', 'w')
inputfile =open('repeated.txt', 'r')

lines_seen_so_far = set()
print("eliminating duplicate  lines.... ")
for line in inputfile:
    if line not in lines_seen_so_far:
        
        outputfile.write(line)

        lines_seen_so_far.add(line)

inputfile.close()
outputfile.close()        

with open('codingal.txt') as fp:
    data1 = fp.read()

with open('sampledoc.txt')as fp:
    data2 = fp.read()

data1 += "\n"
data1 += data2
print("merging two files.....")
with open('merged.txt', 'w') as fp:
    fp.write(data1)        
