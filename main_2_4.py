# Lab No 2

'''
Task 2.4: 
Using the attached file currency.xml, complete the following:
Parse the file and extract the data according to your variant. Perform type conversions if necessary.

variant: Dictionary "NumCode - CharCode"
'''

import xml.etree.ElementTree as ET

# read XML-file
tree = ET.parse("currency.xml")
root = tree.getroot()

# dictionary for NumCode - CharCode
num_to_char = {}

# XML files have a tree structure
# in this case <ValCurs Date="05.10.2023" name="Foreign Currency Market"> (...) </ValCurs> is the root of this file 
# this file has <Valutes> elements. every <Valute> element describes a currency. 
# <Valute> elements are child elements of the root element 
# <NumCode>,  <CharCode>, <Nominal>,  <Name>, <Value> <VunitRate> are child elements of <Valute> 

for valute in root.findall("Valute"):
    num_code = int(valute.find("NumCode").text)   # NumCode as int
    char_code = valute.find("CharCode").text      # CharCode as String
    num_to_char[num_code] = char_code

for num, char in num_to_char.items():
    print(f"{num} - {char}")