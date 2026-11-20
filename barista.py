class MenuItem:
    def __init__(self, name, price):
        self.name = name
        self.price = price

class Order:
    def __init__(self, receipt=[]):
        self.receipt = receipt

    def add_item(self, menu):
        self.menu.append(menu)

    def calculate_taxes(self, receipt):
        tax_rate = 0.07
        total_tax = 0
        for price in receipt:
            total_tax += price * tax_rate
        return total_tax



    def calculate_total(self, receipt):
        
        



    def print_receipt():

    def main():
   
    menu = [
       MenuItem("bagel", 3.00),
       MenuItem("burrito", 5.00),
       MenuItem("ramen", 1.50),
       MenuItem("gum", 0.50)
   ]
     
   order1 = Order([])
   order1.add_item(menu[1])
   order1.add_item(menu[1])
   order1.add_item(menu[3])

   total = order1.calculate_total()
   print("The total due is " + str(total))

   order1.print_reciept()
   

if __name__ == '__main__':
    main()       

