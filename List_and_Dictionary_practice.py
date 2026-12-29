books = [
    {"id" : 1, "Title" : "Harry Potter", "Author" : "J.K. Rowling" , "Year" : 2000 , "Pages" : 334, "Read" : True},
    {"id" : 2,"Title" : "Harry Potter 2", "Author" : "J.K. Rowling" , "Year" : 2004 , "Pages" : 358, "Read" : True},
    {"id" : 3,"Title" : "Tensura", "Author" : "Fuse" , "Year" : 2019 , "Pages" : 138, "Read" : True},
    {"id" : 4,"Title" : "Tensura 2", "Author" : "Fuse" , "Year" : 2020 , "Pages" : 122, "Read" : False},
    {"id" : 5,"Title" : "Die Rebellin", "Author" : "Trudy Caravan" , "Year" : 2013 , "Pages" : 239, "Read" : True},
]

def main():
    while True:
        print("")
        print("-Book Database-")
        print("")
        print("Please input the number of the corresponding function you'd like to use")
        print("")
        print("1: Print all Books")
        print("2: Print unread books")
        print("3: Add a book")
        print("4: Print read books")
        print("5: Calculate total amount of books owned")
        print("6: End Program")
        print("")
        while True:
            inp = input("Please input a Number from 1 - 6: ")
            if inp.isdigit() and 0 < int(inp) < 7:
                inp = int(inp)
                break
            else:
                print("Please input a Number from 1 - 6")
        if inp == 1:
            printall()
        elif inp == 2:
            printunread()
        elif inp == 3:
            addentry()
        elif inp == 4:
            giveread()
        elif inp == 5:
            sumentries()
        elif inp == 6:
            break


def printall():
    for n in books:
        temp = "No"
        if n.get("Read"):
            temp = "Yes"
        print("Id:", n.get("id"), "Title:", n.get("Title"), "Year:", n.get("Year"), "Pages:", n.get("Pages"), "Read:", temp)


def printunread():
        for n in books:
            if not n.get("Read"):
                print("")
                print("Id:", n.get("id"), "Title:", n.get("Title"), "Year:", n.get("Year"), "Pages:", n.get("Pages"))
                print("")

def addentry():
    print("")
    title = input("Please enter the title of the book you wish to enter: ")
    print("")

    Author = input("Please enter the author of the book you wish to enter: ")
    print("")

    while True:
        Year = input("Please enter the year the book you wish to enter was published in: ")
        print("")
        if Year.isdigit():
            break
        
    while True:
            Pages = input("Please enter the total pages the book you wish to enter has: ")
            print("")
            if Pages.isdigit():
                break

    while True:
            tempread = input("Please enter whether you have read the book or not. Type y/n please: ")
            print("")
            if tempread == "y" or tempread == "n":
                break
    read = False
    if tempread == "y":
        read = True

    id = len(books)
    
    books.append({"id" : id,"Title" : title, "Author" : Author, "Year" : Year, "Pages" : Pages, "Read" : read})
    
    if(books[len(books) - 1] == {"id" : id,"Title" : title, "Author" : Author, "Year" : Year, "Pages" : Pages, "Read" : read}):
        print("Book successfully added")
    else:
        print("Failed to add book")


def giveread():
    for n in books :
        if n.get("Read") :
            print("Id:", n.get("id"), "Title:", n.get("Title"), "Year:", n.get("Year"), "Pages:", n.get("Pages"))



def sumentries():
    temp = 0
    for n in books : 
        temp += 1
    print(f"Currently {temp} books are entered into the database")




main()
