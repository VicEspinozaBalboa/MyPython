# file handling
import os

txt_file = open("Intermediate/my_file.txt", "r+") #leer y escribir
#print(txt_file.read())
#print(txt_file.read(10))
print (txt_file.readline())

txt_file.write ("\nAunque tambien me gusta JAva")