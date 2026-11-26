from abc import ABC, abstractmethod
class Client:
    def __init__(self, name : str, email : str, address : str) -> None:
        self.name = name
        self.email = email
        self.address = address

    def __str__(self) -> str:
        return f"{self.name} | {self.email} | {self.address}"

class LineItem:
    def __init__(self, description : str, hours : float, rate_per_hour : float ) -> None:
        self.description = description
        if hours <= 0:
            raise ValueError ("Hours must be greater than 0")
        self.hours = hours
        if rate_per_hour <= 0:
            raise ValueError ("Rate per hour cannot be less than equal to zero.")
        self.rate_per_hour = rate_per_hour

    def __str__(self) -> str:
        return f"{self.description} | {self.hours}hrs @ ₹{self.rate_per_hour}/hr = ₹{self.get_total()}"

    
    def get_total(self) -> float:
        return self.hours * self.rate_per_hour


class TaxCalculator(ABC):
    @abstractmethod
    def calculate(self, amount : float ) -> float:
        pass

    @abstractmethod
    def label(self) -> str:
        pass

class GSTCalculator(TaxCalculator):
    def calculate(self, amount):
        return amount * 0.18

    def label(self):
        return "GST 18%"

class NoTax(TaxCalculator):
    def calculate(self, amount):
        return 0

    def label(self):
        return "Tax Exempt"

class Invoice:
    def __init__(self, invoice_id:str, client : Client, tax_calculator : TaxCalculator):
        self.invoice_id = invoice_id
        self.client = client
        self.tax_calculator = tax_calculator
        self.line_items = [] 

    def add_line_item(self, item : LineItem) -> None :
        self.line_items.append(item)

    def get_subtotal(self) -> float:
        subtotal = 0
        for item in self.line_items:
            subtotal += item.get_total()
        return subtotal

    def get_tax(self) -> float:
        return self.tax_calculator.calculate(self.get_subtotal())

    def get_grand_total(self) -> float:
        return self.get_subtotal() + self.get_tax()


    def __str__(self) -> str:
        line_items_str = "\n\t".join(str(item) for item in self.line_items)
        return(
            f"Invoice #{self.invoice_id} | Client: {self.client}\n"
            f"----------------------------------------------------------"
            f"\n\t{line_items_str}\n"
            f"----------------------------------------------------------\n"
            f"Subtotal: ₹{self.get_subtotal()}\n"
            f"{self.tax_calculator.label()}: ₹{self.get_tax()}\n"
            f"Total: ₹{self.get_grand_total()}"
        )


# Client 1 — with GST
client1 = Client("Rohit Sharma", "rohit@business.com", "Mumbai")
inv1 = Invoice(101, client1, GSTCalculator())
inv1.add_line_item(LineItem("Website Design", 10, 1500))
inv1.add_line_item(LineItem("SEO Setup", 3, 1000))
print(inv1)

# Client 2 — tax exempt
client2 = Client("NGO Trust", "contact@ngo.org", "Delhi")
inv2 = Invoice(102, client2, NoTax())
inv2.add_line_item(LineItem("Logo Design", 5, 800))
print(inv2)