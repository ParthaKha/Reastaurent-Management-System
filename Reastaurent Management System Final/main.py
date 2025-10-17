class Restaurant:
    def __init__(self):
        self.menu = {}
        self.customers = {}


    def show_menu(self):
        print("\n--- Restaurant Menu ---\n")
        for item, price in self.menu.items():
            print(f"{item} - {price} BDT")


    def add_menu_item(self, item, price):
        self.menu[item] = price
        print(f"{item} added to menu with price {price} TAKA")


    def remove_menu_item(self, item):
        if item in self.menu:
            del self.menu[item]
            print(f"{item} removed from menu")
        else:
            print("Item not found in menu.")


    def update_price(self, item, new_price):
        if item in self.menu:
            self.menu[item] = new_price
            print(f"Price of {item} updated to {new_price} TAKA")
        else:
            print("Item not found in menu.")


    def add_customer(self, customer):
        self.customers[customer.email] = customer
        print(f"Customer {customer.name} added.")


    def remove_customer(self, email):
        if email in self.customers:
            del self.customers[email]
            print(f"Customer with email {email} removed.")
        else:
            print("Customer not found.")


    def show_customers(self):
        print("\n--- Registered Customers ---\n")
        for cust in self.customers.values():
            print(f"{cust.name} ({cust.email}) - Balance: {cust.balance} TAKA")




class Customer:
    def __init__(self, name, email, address):
        self.name = name
        self.email = email
        self.address = address
        self.balance = 0
        self.orders = []


    def view_menu(self, restaurant):
        restaurant.show_menu()


    def add_funds(self, amount):
        self.balance += amount
        print(f"{amount} BDT added. Current balance: {self.balance} TAKA")


    def check_balance(self):
        print(f"Current Balance: {self.balance} TAKA")


    def place_order(self, restaurant, item):
        if item not in restaurant.menu:
            print("Item not in menu.")
            return
        price = restaurant.menu[item]
        if self.balance >= price:
            self.balance -= price
            self.orders.append(item)
            print(f"{item} ordered! Remaining balance: {self.balance} TAKA")
        else:
            print("Sorry, Not enough balance to place order.")


    def view_orders(self):
        print(f"{self.name}'s Past Orders:")
        if self.orders:  
            for order in self.orders:
                print(f"- {order}")
        else:
            print("No orders yet.")




class Admin:
    def __init__(self, name):
        self.name = name


    def add_menu_item(self, restaurant, item, price):
        restaurant.add_menu_item(item, price)


    def remove_menu_item(self, restaurant, item):
        restaurant.remove_menu_item(item)


    def update_price(self, restaurant, item, new_price):
        restaurant.update_price(item, new_price)


    def add_customer(self, restaurant, customer):
        restaurant.add_customer(customer)


    def remove_customer(self, restaurant, email):
        restaurant.remove_customer(email)


    def view_customers(self, restaurant):
        restaurant.show_customers()


Mamar_Dukan = Restaurant()
Pranta = Admin("Pranta") # Adding Admin


Pranta.add_menu_item(Mamar_Dukan, "Burger", 150)
Pranta.add_menu_item(Mamar_Dukan, "Pizza", 400)
Pranta.add_menu_item(Mamar_Dukan, "Coke", 50)


customer = Customer("Partha", "partha188@gmail.com", "Dhaka") # Adding customer
Pranta.add_customer(Mamar_Dukan, customer)


# Customer actions
customer.add_funds(500)
customer.view_menu(Mamar_Dukan)
customer.place_order(Mamar_Dukan, "Pizza")
customer.place_order(Mamar_Dukan, "Coke")
customer.view_orders()
customer.check_balance()


# Admin views customer
Pranta.view_customers(Mamar_Dukan)
