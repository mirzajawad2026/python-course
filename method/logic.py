string1 = "pyhton is amazing language"
print(string1.upper()) # convert all lower case cahracter into uper case cahracter
string2 = "Pthon Is Amazing Language"
print(string2.lower()) # convert all upper case cahracter into lower case cahracter
string3 = "Pthon IS AmaZing LANguaGe"
print(string3.swapcase()) # toggle methode of upper and lower (if chracter is lower it convert into upper if chracteris upper it convert into lower
print(string1.startswith("py")) # to chech what does this string start with this letter
print(string1.endswith("age")) # to chech what does this string end with this letter
print(string1.count("i")) # to chech how many times this word or letter are used in this string
print(string1.find("l")) # to find the index of passing argument chracter
print(string1.index("l")) #same like as find
string4 = "PyhtonisaAmazingLanguage"
print(string4.isalpha()) # to chech what does all string have a alphabet ...space is not alphabet
string5 = 34
print(string5.is_integer()) # to chech what does all data have a number ...
string6 = "MyNameIsMirzaMuhammadJawadAliKAzmi143"
print(string6.isalnum()) # to chech what does  data contain have a number or string
