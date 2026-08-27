#Task 1 - Pakistani Mobile Number Processor

# class MobileNumber():
#     def __init__(self,phone):
#         self.phone = phone

#     def get_network_prefix(self):
#         return self.phone[:4]

#     def get_last_digits(self):
#         return self.phone[-4:]

#     def display(self):
#         print("Mobile Number:",self.phone)
#         print("Network Prefix:",self.get_network_prefix())
#         print("Last 4 Digits:",self.get_last_digits())

# phone = ["03001234567","03111234567","03331234567","03451234567","03221234567"]
# for num in phone:
#     m1 = MobileNumber(num)
#     m1.display()

#Task 2 - Pakistani E-Commerce Order Tracker
class Orders:
    def __init__(self,order_number):
        self.order_number = order_number

    def get_country_code(self):
        return self.order_number[:2]

    def get_city_code(self):
        return self.order_number[3:6]

    def get_year(self):
        return self.order_number[7:11]

    def get_order_number(self):
        return self.order_number[-3:]

    def display(self):
        print("\n")
        print("Order:", self.order_number)
        print("Country Code:",self.get_country_code())
        print("Country Code:",self.get_city_code())
        print("Country Code:",self.get_year())
        print("Country Code:",self.get_order_number())

order_number = ["PK-KHI-2026-001","PK-LHR-2026-002","PK-ISB-2026-003","PK-KHI-2026-004","PK-RWP-2026-005"]
for num in order_number:
    on = Orders(num)
    on.display()
