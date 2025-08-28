# main.py
from zd_1 import main as zd_1
from zd_2 import main as zd_2
from zd_3 import main as zd_3
import asyncio

def main():
    print("Select execution method:")
    print("1 - Multithreading")
    print("2 - Multiprocessing") 
    print("3 - Asynchronous")
    
    choice = input("Your choice: ")
    
    if choice == '1':
        zd_1()
    elif choice == '2':
        zd_2()
    elif choice == '3':
        asyncio.run(zd_3())
    else:
        print("Invalid choice. Please try again.")

if __name__ == '__main__':
    main()