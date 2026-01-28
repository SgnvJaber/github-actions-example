class Car:
    #Properties / Attributes / Features
    def __init__(self,manufacturer,model,price,year,has_abs):
        self.manufacturer = manufacturer
        self.model = model
        self.price = price
        self.year = year
        self.has_abs = has_abs

    #Methods
    def show_details(self):
        print(f"Manufacturer: {self.manufacturer}")
        print(f"Model: {self.model}")
        print(f"Year: {self.year}")
        print(f"Has Abs? {self.has_abs}")

    def print_abs(self):
        if self.has_abs:
            print("Good Car!")
        else:
            print("Bad Car!")




