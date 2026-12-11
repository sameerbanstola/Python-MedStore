from datetime import datetime

class Invoice:

    def generate_sales_invoice(self, med, qty, unit, total, discount=0):
        filename = f"sales_{datetime.now().strftime('%Y%m%d%H%M%S')}.txt"

        with open(filename, "w") as file:
            file.write("===== SALES INVOICE =====\n")
            file.write(f"Customer Name: {customer_name}\n")
            file.write(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            file.write("----------------------------\n")
            file.write(f"Medicine: {med['name']}\n")
            file.write(f"Brand: {med['brand']}\n")
            file.write(f"Unit: {unit}\n")
            file.write(f"Quantity: {qty}\n")
            file.write(f"Discount: {discount}\n")
            file.write(f"Total: {total}\n")
            file.write("----------------------------\n")        
        print("Invoice generated:", filename)


    def generate_restock_invoice(self, med, qty):
        filename = f"restock_{datetime.now().strftime('%Y%m%d%H%M%S')}.txt"

        with open(filename, "w") as file:
            file.write("===== RESTOCK INVOICE =====\n")
            file.write(f"Date: {datetime.now()}\n")
            file.write(f"Medicine: {med['name']}\n")
            file.write(f"Brand: {med['brand']}\n")
            file.write(f"Quantity Added: {qty}\n")

        print("Restock invoice generated:", filename)
        
        
        
