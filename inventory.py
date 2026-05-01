from tabulate import tabulate

#========The beginning of the class==========
class Shoe:
    ''' A Class representing shoe stock-taking information
    
    Attributes:
        country (str): the storage country name
        code (str): the product code
        product(str): the product name
        cost (int): the product cost
        quantity (int)
    '''

    def __init__(self, country, code, product, cost, quantity):
        '''Initialise a Shoe object.            
            
        Args:
           country (str): the storage country name
           code (str): the product code
           product(str): the product name
           cost (int): the product cost
           quantity (int)
        '''
        self.country = country
        self.code = code
        self.product = product
        self.cost = cost
        self.quantity = quantity

    def get_cost(self):
        ''' 
        Returns the cost of the shoes based on the code provided
        '''
        
        return self.cost

    def get_quantity(self):
        '''
        Returns the quantity of shoes based on the code provided
        '''

        return self.quantity
    
    def __str__(self):
        '''
        Returns a user-friendly string representation of Shoe object.
        '''
        return f"\nCountry: {self.country}\nCode: {self.code}\nProduct name: {self.product}\nProduct cost: $ {self.cost}\nAvailable stock: {self.quantity} items\n"

#=============Shoe list===========
'''
The list will be used to store a list of objects of shoes.
'''
shoe_list = []


#==========Functions outside the class==============
def read_shoes_data():
    '''
    This function opens and reads the file inventory.txt,
    create a shoes object with the data
    and appends this object into the shoes list. 

    '''
    try:
        with open("inventory.txt","r",encoding='utf-8') as file:
            next(file)
            for line in file:
                shoe_object = line.strip().split(",")
                shoe_list.append(Shoe(shoe_object[0], shoe_object[1],shoe_object[2],int(shoe_object[3]),int(shoe_object[4])))
                
    except FileNotFoundError:
        print("No file found")

def capture_shoes():
    
    '''
    A function that requires user input about a shoe and uses the input to
    create a shoe object and adds it to the shoe list.

    Args:
        country (str): the storage country name
        code (str): the product code
        product(str): the product name
        cost (int): the product cost
        quantity (int)
    '''
    country = input("Please enter the Country: ").capitalize()
    code = input("Please enter the product code ex. SKU23487: ")
    product = input("Please enter the product name: ")

    while True:
        try:
            cost = int(input("Please enter the product cost in $: "))
            break
                
        except ValueError:
            print("Please enter a valid number")
    
    while True:
        try:    
            quantity = int(input("Please enter the available stock quantity: "))
            break

        except ValueError:
            print("Please enter a valid number")

    new_shoe = Shoe(country, code, product, cost, quantity)
    shoe_list.append(new_shoe)

def view_all():
    '''
    A function to display all the inventory details of the shoes
    in table format
    '''
    # if list is empty, populate it
    if not shoe_list:
        read_shoes_data()

    # Create empty list for table
    table_data = []

    # Loop through shoe_list, extract individual attributes from each object
    # and append them to table data list

    for shoe in shoe_list:
        table_data.append([
            shoe.country,
            shoe.code,
            shoe.product,
            shoe.cost,
            shoe.quantity
        ])
    
    # Print using tabulate
    print(tabulate(table_data, headers=["Country", "Code", "Product", "Cost", "Quantity"]))

def re_stock():
    
    '''
    A function that finds the shoe object with the lowest quantity,
    ask the user if they want to restock and add this quantity of shoes and then updates
    the list and the file.
    '''
    # find the lowest quantity
    lowest_shoe = min(shoe_list, key=lambda shoe: shoe.quantity)
        
    # ask user if they want to increase 
    while True:
        stock_choice = input(f"The stock level of {lowest_shoe.product} is {lowest_shoe.quantity}. Do you want to replenish? yes/no: ").strip().lower()
    
        if stock_choice == "yes":
            try:
                stock_increase = int(input("How many units do you wish to add? "))
                lowest_shoe.quantity += stock_increase
                print(f"The stock of {lowest_shoe.product} has been updated. Total stock is now: {lowest_shoe.quantity} items")
                
                # update file with new quantity
                with open("inventory.txt","r") as file:
                    lines = file.readlines()
                    
                    for i, line in enumerate(lines):
                        data = line.strip().split(",")
                        if data[1] == lowest_shoe.code:
                            data[4] = str(lowest_shoe.quantity)
                            lines[i] = ",".join(data) + "\n"
                with open("inventory.txt", "w") as file:
                    file.writelines(lines)

                break
                        
            except ValueError:
                print("Value not recognised. Please enter a number.")
                        
        elif stock_choice == "no" :
            return

        else:
            print("Please enter yes or no")

def search_shoe(target, shoes):
    '''
     A function that searches for a shoe from the list
     using the shoe code and returns this object
    '''
    for shoe in shoes:
        if shoe.code.strip().upper() == target:
            return shoe
                    
    return None


def value_per_item():
    '''
    A function that calculates the total value for each item
    and prints this information on the console for all the shoes.
    '''
    table_data = []

    for shoe in shoe_list:
        value = shoe.cost*shoe.quantity
        
        table_data.append([
            shoe.product,
            shoe.code,
            shoe.cost,
            shoe.quantity,
            value
            ])
    
    # Print using tabulate
    print(tabulate(table_data, headers=["Product", "Code", "Cost", "Quantity", "Value"]))
        

def highest_qty():
    '''
    A function that determines the product with the highest quantity and
    print this shoe as being for sale.
    '''

    highest_shoe = max(shoe_list, key=lambda shoe: shoe.quantity)
    print(f"{highest_shoe.product} has {highest_shoe.quantity} items in stock and is available for sale.")


#==========Main Menu=============
'''
Create a menu that executes each function above.
This menu should be inside the while loop. Be creative!
'''
def main_menu():
    while True:
        print("\n===== Shoe Inventory Menu =====")
        print("1. View all shoes")
        print("2. Add new shoe")
        print("3. Re-stock shoes")
        print("4. Search shoe")
        print("5. Value per item")
        print("6. Highest quantity")
        print("0. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            view_all()

        elif choice == "2":
            capture_shoes()

        elif choice == "3":
            re_stock()

        elif choice == "4":
            code = input("Enter shoe code: ").strip().upper()
            result = search_shoe(code, shoe_list)

            if result:
                print(result)
            else:
                print("Shoe not found")

        elif choice == "5":
            value_per_item()

        elif choice == "6":
            highest_qty()

        elif choice == "0":
            print("Goodbye!")
            break

        else:
            print("Invalid choice, please try again.")

read_shoes_data()
main_menu()