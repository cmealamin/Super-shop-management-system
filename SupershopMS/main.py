from add import add_product
from delete import delete_product
from update import update_marks
from show import display_product
from department import show_category
from report import generate_report
from search import search_product

 
# MAIN FUNCTION: Menu-driven program
def main():
    while True:
        print("\n" + "=" * 35)
        print("   SUPERSHOP MANAGEMENT SYSTEM")
        print("=" * 35)
        print("1. Add Product")
        print("2. Search Product")
        print("3. Update Price")
        print("4. Delete Product")
        print("5. Display All Product")
        print("6. Show Category")
        print("7. Generate Report")
        print("0. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_product()
        elif choice == "2":
            search_product()
        elif choice == "3":
            update_marks()
        elif choice == "4":
            delete_product()
        elif choice == "5":
            display_product()
        elif choice == "6":
            show_category()
        elif choice == "7":
            generate_report()
        elif choice == "0":
            print("Thank you for using the system!")
            break
        else:
            print("Invalid option. Please try again.")
if __name__ == "__main__":
    main() 