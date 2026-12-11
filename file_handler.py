class FileHandler:

    def read_file(self):
        medicines = []

        try:
            with open("medicine.txt", "r") as file:
                for line in file:
                    data = line.strip().split(",")

                    med = {
                        "name": data[0],
                        "brand": data[1],
                        "quantity": int(data[2]),
                        "rate_per_tablet": int(data[3]),
                        "rate_per_strip": int(data[4]),
                        "tablets_per_strip": int(data[5])
                    }

                    medicines.append(med)

        except FileNotFoundError:
            print("File not found!")

        return medicines


    def write_file(self, medicines):
        with open("medicine.txt", "w") as file:
            for med in medicines:
                line = f"{med['name']},{med['brand']},{med['quantity']},{med['rate_per_tablet']},{med['rate_per_strip']},{med['tablets_per_strip']}\n"
                file.write(line)