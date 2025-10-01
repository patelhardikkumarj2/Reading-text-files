# Use words.txt as the file name
fname = input("Enter file name: ")
f2name = "C:\\Users\\91972\\Downloads\\" + fname
fhndl = open(f2name)
data = fhndl.read()
strpdt= data.rstrip()
print(strpdt.upper())