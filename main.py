class Currency:
    def __init__(self, name, rate):
        self.name = name
        self.rate = rate

class Exchange:
    def __init__(self):
        self.currencies = {}

    def add_currency(self, currency):
        self.currencies[currency.name] = currency

    def remove_currency(self, name):
        if name in self.currencies:
            del self.currencies[name]

    def exchange(self, amount, from_currency, to_currency):
        if from_currency in self.currencies and to_currency in self.currencies:
            return amount * self.currencies[from_currency].rate / self.currencies[to_currency].rate
        else:
            return None

class Simulator:
    def __init__(self):
        self.exchange = Exchange()

    def run(self):
        while True:
            print("1. Add currency")
            print("2. Remove currency")
            print("3. Exchange")
            print("4. Exit")
            choice = input("Choose an option: ")
            if choice == "1":
                name = input("Enter currency name: ")
                rate = float(input("Enter currency rate: "))
                self.exchange.add_currency(Currency(name, rate))
            elif choice == "2":
                name = input("Enter currency name: ")
                self.exchange.remove_currency(name)
            elif choice == "3":
                amount = float(input("Enter amount: "))
                from_currency = input("Enter from currency: ")
                to_currency = input("Enter to currency: ")
                result = self.exchange.exchange(amount, from_currency, to_currency)
                if result is not None:
                    print(f"{amount} {from_currency} is equal to {result} {to_currency}")
                else:
                    print("Invalid currency")
            elif choice == "4":
                break
            else:
                print("Invalid option")

def main():
    simulator = Simulator()
    simulator.run()

if __name__ == "__main__":
    main()