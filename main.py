from file_handler import FileHandler
from invoice import Invoice
from operations import Operations

class MainSystem:

    def __init__(self):
        self.file_handler = FileHandler()
        self.operations = Operations()
        self.invoice = Invoice()

        self.medicines = self.file_handler.read_file()


    def run(self):
        while True:
            print("\n===== MedStore System =====")
            print("1. Display Medicines")
            print("2. Sell Medicine")
            print("3. Restock Medicine")
            print("4. Exit")

            choice = input("Enter choice: ")

            if choice not in ["1", "2", "3", "4"]:
                print("Invalid choice!")
                continue

            if choice == "1":
                self.operations.display_medicines(self.medicines)

            elif choice == "2":
                result = self.operations.sell_medicine(self.medicines)

                if result:
                    if len(result) == 5:
                        total, med, unit, qty, discount = result
                    else:
                        total, med, unit, qty = result
                        discount = 0

                    self.invoice.generate_sales_invoice(med, qty, unit, total, discount)
                    self.file_handler.write_file(self.medicines)

            elif choice == "3":
                result = self.operations.restock_medicine(self.medicines)

                if result:
                    med, qty = result
                    self.invoice.generate_restock_invoice(med, qty)
                    self.file_handler.write_file(self.medicines)

            elif choice == "4":
                print("Exiting...")
                break

            else:
                print("Invalid choice!")


    
if __name__ == "__main__":
    system = MainSystem()
    system.run()