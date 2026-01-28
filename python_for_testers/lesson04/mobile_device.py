class MobileDevice:
    #Attributes / Features
    model = ""
    os = ""
    version = 0.0
    has_flash = False
    price = 0.0

    #Methods
    def print_parameters(self):
        print("Model: " ,self.model)
        print("OS: " , self.os)
        print("Version: ",self.version)
        print("Has Flash ? ",self.has_flash)
        print("Price:",self.price)

mobile1 = MobileDevice()
mobile1.model = "Samsung"
mobile1.os = "Android"
mobile1.version = 16.0
mobile1.price = 800
mobile1.has_flash = False
mobile1.print_parameters()



