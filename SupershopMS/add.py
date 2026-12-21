from data import product_dic, DEFAULT_MESSAGE, find_product, get_product_identity
# FUNCTION: Add a new product
def add_product():
    print("\n--- Add New product ---")
    product_id = input("Enter product ID: ").strip()

    if not product_id:
        print("product ID cannot be empty.")
        return
    if find_product(product_id) is not None:
        print("This product ID already exists!")
        return

    name = input("Enter Name: ").strip()
    category = input("Enter category: ").strip()

    try:
        discount_price = int(input("Enter discount Price: "))
        price = float(input("Enter Price (0-1000): "))

        if discount_price <= 0 or not 0 <= price <= 1000:
            print("Invalid discount_price or price.")
            return

    except ValueError:
        print("Please enter valid Price.")
        return

    # DICTIONARY: Store one student's information
    product = {
        "product_id": product_id,
        "product_name": product_name,
        "discount_price": discount_price,
        "category": category,
        "price": price
    }

    # LIST: Add the dictionary to the list
    product_dic.append(product)

    print("product added successfully!")
