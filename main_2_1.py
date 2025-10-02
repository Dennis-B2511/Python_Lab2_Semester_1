# Lab No 2

'''
Task 2.1: 
Output the number of records where the Title field string is longer than 30 characters.
'''

import csv



def print_title_longer_then_30(book_file):
    book_file.seek(0)  # move the cursor to the beginning
    reader = csv.DictReader(book_file, delimiter=';')
    counter = 0
    for row in reader:
        if len(row['Book-Title']) > 30:
            booktitle = row['Book-Title']
            print(booktitle, end=';')
            counter += 1

    print(f"\nBook-Titles who are longer then 30 characters are: {counter}")      

     
            
    
with open('books-en.csv') as book_file:
    print_title_longer_then_30(book_file)

   
 







   
   