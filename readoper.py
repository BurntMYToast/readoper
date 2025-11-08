file_read = open('Codingal.txt','r')
print("file in read mode -")
print(file_read.read())
file_read.close()

file_write = open('Codingal.txt','w')
print("File in write mode.......")
file_write.write("Hi, im a penguin im 1 years old")
file_write.close()

file_append = open('Codingal.txt','a')
print("\n File in append mode.......")
file_append.write("Hi im a penguin im 1 years old")
file_append.close()