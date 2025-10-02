# Lab No 2

'''
Task 2 Additional 1: 
Output a list of all tags without repetitions (for books-en.csv - a list of publishers without repetitions).
'''

import csv

     
def list_of_publisher(book_file):
    book_file.seek(0) 
    reader = csv.DictReader(book_file, delimiter=';')
    i = 0

    # generates a list of Publisher
    publisher_list = []
    for row in reader:
        publisher_list.append(row['Publisher'])

    # dublication check
    seen = set()
    publisher_list_without_repetitions = []
    for item in publisher_list:
        if item not in seen:
            publisher_list_without_repetitions.append(item)
            seen.add(item)
    
    for publisher in publisher_list_without_repetitions: 
        print(f"{i}. {publisher}")
        i += 1
                 

            
with open('books-en.csv') as book_file:
    list_of_publisher(book_file)