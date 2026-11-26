class Address:
    def __init__(self, street: str, city: str, pincode: str) -> None:
        self.street = street
        self.city = city
        self.pincode = pincode

    def __str__(self) -> str:
        return f"{self.street}, {self.city} - {self.pincode}"

class Product:
    def __init__(self, name : str, price : int) -> None:
        self.name = name
        if price<=0:
            raise ValueError("Price can not be less than or equal to zero.")
        self.price = price

    def __str__(self) -> str:
        return f"{self.name} - ₹{self.price}"

class OrderItem:
    def __init__(self, product : Product,  quantity : int):
        self.product = product
        if quantity<=0:
            raise ValueError("Quantity can not be less than or equal to zero.")
        self.quantity = quantity
        

    def __str__(self) -> str:
        return f"{self.product.name} x{self.quantity} = ₹{self.get_total()}"
    
    def get_total(self) -> float:
        return self.product.price * self.quantity

class Order:
    def __init__(self, order_id : str, customer_name : str, address : Address) -> None:
        self.order_id = order_id
        self.customer_name = customer_name
        self.address = address
        self.items = []

    def add_item(self, item : OrderItem) -> None:
        self.items.append(item)

    def get_total(self) -> float:
        total = 0

        for item in self.items:
            total += item.get_total()

        return total
    def __str__(self) -> str:
        items_str = "\n\t".join(str(item) for item in self.items)
        return (
            f"Order #{self.order_id} | Customer: {self.customer_name}\n"
            f"Delivery: {self.address}\n"
            f"Items:\n\t{items_str}\n"
            f"Grand Total: ₹{self.get_total()}"
        )

addr = Address("123 MG Road", "Indore", "452001")

laptop = Product("Laptop", 45000)
mouse = Product("Mouse", 600)
hub = Product("USB Hub", 700)

item1 = OrderItem(laptop, 1)
item2 = OrderItem(mouse, 2)
item3 = OrderItem(hub, 3)

order = Order(1001, "Adarsh", addr)
order.add_item(item1)
order.add_item(item2)
order.add_item(item3)

print(order)