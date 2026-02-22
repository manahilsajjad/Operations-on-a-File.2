with open('Text2.txt','w') as file:
    file.write('Hello whats your name ? My name is Manahil')
file.close()

with open('Text2.txt','r') as file:
    data= file.readlines()
    print("Word in this file are...")
    for line in data:
        word=line.split()
        print (word)
file.close()