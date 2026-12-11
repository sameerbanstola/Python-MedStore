class Operations:

    def display_medicines(self, medicines):
        print("\nAvailable Medicines:\n")
        print("Name\t\tBrand\tQty\tTablet\tStrip")

        for med in medicines:
            print(f"{med['name']}\t{med['brand']}\t{med['quantity']}\t{med['rate_per_tablet']}\t{med['rate_per_strip']}")


    def sell_medicine(self, medicines):
        name = input("Enter medicine name: ")

        for med in medicines:
            if med["name"].lower() == name.lower():

                print("1. Tablet")
                print("2. Strip")
                choice = input("Choose unit: ")

                if choice not in ["1", "2"]:
                            print("Invalid choice!")
                            return

                try:
                 qty = int(input("Enter quantity: "))
                except ValueError:
                     print("Invalid input! Please enter a number.")
                     return
                
                if choice == "1":
                    if qty <= med["quantity"]:
                        total = qty * med["rate_per_tablet"]
                        med["quantity"] -= qty
                        return total, med, "Tablet", qty
                    else:
                        print("Not enough stock!")

                elif choice == "2":
                    tablets_needed = qty * med["tablets_per_strip"]

                    if tablets_needed <= med["quantity"]:
                        total = qty * med["rate_per_strip"]

                        discount = 0
                        if qty >= 2:
                            discount = total * 0.05
                            total -= discount

                        med["quantity"] -= tablets_needed
                        return total, med, "Strip", qty, discount
                    else:
                        print("Not enough stock!")

        print("Medicine not found!")
        return None


    def restock_medicine(self, medicines):
        try:
            qty = int(input("Enter quantity to add: "))
        except ValueError:
            print("Invalid input! Please enter a number.")
            return

        for med in medicines:
            if med["name"].lower() == name.lower():
                qty = int(input("Enter quantity to add: "))
                med["quantity"] += qty
                return med, qty

        print("Medicine not found!")
        return None