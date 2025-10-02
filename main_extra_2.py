# Lab No 2

'''
Task 2 Additional 2: 
Output the 20 most popular books.
'''

import csv

def print_20_most_popular(book_file):
    book_file.seek(0)  
    reader = csv.DictReader(book_file, delimiter=';')

    # read all books and write a new list books with the relevant information
    books = []
    for row in reader:
        booktitle = row['Book-Title']
        downloads = int(row['Downloads'])  # I have to convert into int because it was a string before
        books.append((booktitle, downloads))

    # sort the books: main factor for popularity is downloads 

    '''
    for me: 
    sorted(iterable, key=None, reverse=False)
    literable =     data I want to use
    key       =     function, which desides which criteria I want to use to sort
    reverse   =     False == sort from f.ex: 0...100 , True == sort from f.ex 100...0 
    books is now a list of tuples [("Book-Title", Downloads),.......]
    key = lamda x: x[1] says that you sorting criteria is the second element (=Downloads) of your tuple.
                    with lamda we can do a little function 

    '''
    books_sorted = sorted(books, key=lambda x: x[1], reverse=True)

    # print 20 most popular 
    for i, (booktitle, downloads) in enumerate(books_sorted[:20], start=1):
        print(f"{i}. {booktitle} (Downloads: {downloads})")
            

        

     
            
    
with open('books-en.csv') as book_file:
    print_20_most_popular(book_file)