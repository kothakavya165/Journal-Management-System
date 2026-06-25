FILENAME='Journal.txt'
def write_entry():
    entry=input("Enter the journal entry")
    with open(FILENAME,'a') as file:
        file.write(entry)
def read_all():
    with open(FILENAME,'r') as file:
        print(file.read())
def search():
    keyword=input("Enter keyword to search:")
    with open(FILENAME,'r') as file:
        all_lines=file.readlines()
        for line in all_lines:
            if keyword.lower() in line.lower():
                print(line.strip())
                return
    print("NO matching entries.")
def main_menu():
    while True:
        print('\n======File Journal Menu=====')
        print('1.Add entry')
        print('2.Read all entries')
        print('3.Search entires')
        print('4.Exit')
        choice=input('Choose option:')
        if choice=='1':
            write_entry()
        elif choice=='2':
            read_all()
        elif  choice=='3':
            search()
        elif choice=='4':
            print("Goodbye")
            break
        else:
             print("Invalid choice.")
if __name__=='__main__':
    main_menu()