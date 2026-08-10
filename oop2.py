class MobilePhone:
    count = 0 #class variable
    def __init__(self, name, brand, price):
        self.name = name
        self.brand = brand
        self.price = price
        MobilePhone.count+=1

    def display_info(self):
        print(f"Name: {self.name}, Brand: {self.brand}, Price: {self.price}")


m1 = MobilePhone("Samsung M62","Samsung",40000)
m2 = MobilePhone("Iphone 15", "Apple",80000)
m3 = MobilePhone("Iphone 13","Apple", 70000)
m4 = MobilePhone("Samsung S24","Samsung", 110000)

mobiles = [m1, m2, m3, m4]
for mo in mobiles:
    mo.display_info()


print("The total no of Mobile Phones are",MobilePhone.count)