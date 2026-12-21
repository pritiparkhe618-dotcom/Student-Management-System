from collections import deque
products = {}
product_codes = set()


def add_product():
    code = input("Enter product code: ")

    if code in product_codes:
        print("Product code already exists!")
        return

    name = input("Enter product name: ")
    quantity = int(input("Enter quantity: "))

    products[code] = {
        "name": name,
        "quantity": quantity
    }

    product_codes.add(code)

    print("Product added successfully!")


def search_product():
    code = input("Enter product code to search: ")

    if code in products:
        print("Product Found!")
        print("Code:", code)
        print("Name:", products[code]["name"])
        print("Quantity:", products[code]["quantity"])

        # STACK: Store viewed products
        history.append(code)

    else:
        print("Product not found!")


# ===================================
# QUEUE: CUSTOMER ORDERS (FIFO)
# ===================================

orders = deque()


def add_order():
    code = input("Enter product code for order: ")

    if code not in products:
        print("Product not found!")
        return

    quantity = int(input("Enter order quantity: "))

    if quantity <= 0:
        print("Quantity must be positive!")
        return

    if quantity > products[code]["quantity"]:
        print("Insufficient stock!")
        return

    orders.append((code, quantity))

    print("Order added to queue!")


def process_order():
    if not orders:
        print("No orders waiting!")
        return

    code, quantity = orders.popleft()

    products[code]["quantity"] -= quantity

    print("Order processed successfully!")
    print("Product:", products[code]["name"])
    print("Quantity:", quantity)


# ===================================
# STACK: PRODUCT VIEW HISTORY
# ===================================

history = []


def go_back():
    if len(history) >= 2:
        history.pop()

        previous_code = history[-1]

        print("Previous Product:")
        print(products[previous_code])

    else:
        print("No previous product available!")


# ===================================
# LINKED LIST
# ===================================

class Node:
    def _init_(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def _init_(self):
        self.head = None

    def add(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head

        while current.next:
            current = current.next

        current.next = new_node

    def display(self):
        current = self.head

        if current is None:
            print("Linked list is empty!")
            return

        while current:
            print(current.data, end=" -> ")
            current = current.next

        print("None")


product_list = LinkedList()


def show_linked_list():
    product_list.head = None

    for product in products.values():
        product_list.add(product["name"])

    print("Products in Linked List:")
    product_list.display()


# ===================================
# TREE: GROCERY CATEGORIES
# ===================================

class TreeNode:
    def __init__(self, name):
        self.name = name
        self.children = []


def display_tree(node, level=0):
    print("  " * level + node.name)

    for child in node.children:
        display_tree(child, level + 1)


root = TreeNode("Grocery")

drinks = TreeNode("Drinks")
food = TreeNode("Food")
household = TreeNode("Household")

root.children.append(drinks)
root.children.append(food)
root.children.append(household)

drinks.children.append(TreeNode("Milk"))
drinks.children.append(TreeNode("Juice"))

food.children.append(TreeNode("Rice"))
food.children.append(TreeNode("Wheat"))

household.children.append(TreeNode("Soap"))
household.children.append(TreeNode("Detergent"))


def show_category_tree():
    print("Grocery Category Tree:")
    display_tree(root)


# ===================================
# MAIN MENU
# ===================================

def main():

    while True:

        print("\n===== GROCERY SHOP SYSTEM =====")
        print("1. Add Product")
        print("2. Search Product")
        print("3. Add Customer Order")
        print("4. Process Customer Order")
        print("5. Go Back to Previous Product")
        print("6. Display Linked List")
        print("7. Display Category Tree")
        print("8. Display All Products")
        print("9. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_product()

        elif choice == "2":
            search_product()

        elif choice == "3":
            add_order()

        elif choice == "4":
            process_order()

        elif choice == "5":
            go_back()

        elif choice == "6":
            show_linked_list()

        elif choice == "7":
            show_category_tree()

        elif choice == "8":
            for code, details in products.items():
                print(code, details)

        elif choice == "9":
            print("Thank you for using Grocery Shop System!")
            break

        else:
            print("Invalid choice! Try again.")


main()