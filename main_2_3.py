# Lab No 2

'''
Task 2.3: 
Implement a generator of bibliographic references in the format <author>. <title> - <year> 
for 20 records. The records are chosen arbitrarily. Save the list as a separate text file with line numbering.
'''

import csv
import random
     
def generate_20_random_bibliographic_references(book_file):
    book_file.seek(0) 
    reader = csv.DictReader(book_file, delimiter=';')

    # generates a list of author, title and year
    author_title_year_list = []
    for row in reader:
        author_title_year_list.append((row['Book-Author'], row['Book-Title'], row['Year-Of-Publication']))

    # dublication check
    '''
    How does it work?
    First I generate a set() "seen". This set will be used to check if an item has already been seen. 
    I also generate a new list unique_list[]. In this list I want to write all items without dublications.
    I check for every item in my author_title_year_list if this item is in my set "seen". If not I append this item
    in my unique_list and add it additionally to my set. 

    '''
    seen = set()
    unique_list = []
    for item in author_title_year_list:
        if item not in seen:
            unique_list.append(item)
            seen.add(item)
    
    # sample choses 20 rows of the list 
    sample = random.sample(unique_list, 20)

    # write a new txt.file
    '''
    I create a new file "random_books.txt"; 
    What does the "w" do? -> The "w" means write: t will create the file if it doesn't exist, or overwrite it if it does.
    After that I loops through my collection "sample", which contains 20 random tuples (author, title, year).
    enumerate(..., start=1) gives each tuple a number (i), starting from 1. If I didn#t write start = 1, it would start by 0
    '''
    with open("random_books.txt", "w") as write_book_file:
        for i, (author, title, year) in enumerate(sample, start=1):
            write_book_file.write(f"{i}. {author}. {title} - {year}\n")
    
        
with open('books-en.csv') as book_file:
    generate_20_random_bibliographic_references(book_file)
