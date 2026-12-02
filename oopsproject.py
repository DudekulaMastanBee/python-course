#oops project --> Library management system
#1. add book
#2.display available book
#3.issue or diplay selected book
#4.return book
#5.delete book--> if the book is not available 
#6. exit

'''b={'name':'uday'}
b['name']='bhanu'
print(b)'''

class Library() :
    def __init__(self) :
        self.books={}
        
    def add_book(self):
        book_id=int(input("Enter Book ID:"))
        if book_id not in self.books :
            book_name=input("Enter book name:")
            book_auther=input("Enter book auther:")
            self.books[book_id]=({"name":book_name,"auther":book_auther, "status":"available"})
            print("book added successfully!!!!...")
        else :
            print("Book is already exist")
            
    def available_book(self):
        found = False
        for book_id, details in self.books.items() :
            if details["status"]=="available" :
                print("----------------------------")
                print("Book ID:",book_id)
                print("Book names:",details["name"])
                print("Book auther:",details["auther"])
                print("----------------------------")
                found=True
        if found :
            print("Displayed successfully")
        else :
            print("No available records")
            
    def issue_book(self):
        n=int(input("Enter ID:"))
        if n in self.books :
            if self.books[n]["status"]=="available":
                self.books[n]["status"]="issued"
                print("book issued successfully")
        else :
            print("the book is not available")
            
    def return_book(self) :
        book_id=int(input("Enter ID:"))
        if self.books[book_id]["status"]=="issued":
            self.books[book_id]["status"]="available"
            print("the book is returned succesffully")
        else :
            print("the book is not issued")
            
    def delete_book(self):
        book_id=int(input("Enter ID:"))
        if self.books[book_id]["status"]=="available":
            del self.books[book_id]
            print("deleted successfully")
        else :
            print("the book is issued")
l=Library()
l.add_book()
while True :
    print("1.add_book")
    print("2.display_books")
    print("3.issue_book")
    print("4.return_book")
    print("5.delete_book")
    option=int(input("Enter your option:"))
    if option==1 :
        l.add_book()
    elif option==2 :
        l.available_book()
    elif option==3 :
        l.issue_book()
    elif option==4 :
        l.return_book()
    elif option ==5 :
        l.delete_book()
    elif option ==6 :
        break
    else :
        print("the option is invalid please enter valid option")
        



