class Book:
    def __init__(self, title, author,checked_out=False):
        self.title = title
        self.author = author
        self.checked_out = checked_out

    def check_out(self):
        if not self.checked_out:
            self.checked_out = True
            return True
        return False

def main():
    book1 = Book("Salt to the Sea", "Ruta Sepetys", False)
    book2 = Book("Guardian of the Gate", "Michelle Zink", False)
    book3 = Book("Propechy of the Sisters", "Michelle Zink", False)

    shelf = [book1, book2, book3]

    for book in shelf:
        if shelf[1].check_out() == True:
            print(shelf[1].title + " has been checked out") 
    
    total = 0
    for book in shelf:
        if book.checked_out == False:
            total += 1
    print("There are " + str(total) + " available books")

if __name__ == '__main__':
    main()