
new_file=open('new_file2.txt','x')
new_file.close()
import os
print("Cheking if the file exists or not")
if os.path.exists('new_file.txt'):
    os.remove('Text3.txt')
else:
    print("File does not exist")
My_file= open('my_file2.txt','w')
My_file.write("This is my new file.")
My_file.close()

os.remove('Text4.txt')

os.rmdir('Hello')