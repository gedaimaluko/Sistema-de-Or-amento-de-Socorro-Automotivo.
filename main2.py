
from abc import ABC, abstractmethod


class PricingStrategy(ABC):

    @abstractmethod
    def calculate(self, distance):
        pass


class BatteryJumpStart(PricingStrategy):

    def calculate(self, distance):
        return 50 + (distance * 2)


class TireChange(PricingStrategy):

    def calculate(self, distance):
        return 70 + (distance * 2.50)


class EmergencyFuel(PricingStrategy):

    def calculate(self, distance):
        return 40 + (distance * 3)


class RoadsideAssistanceQuote:

    def __init__(self, customer, vehicle, strategy):
        self.customer = customer
        self.vehicle = vehicle
        self.strategy = strategy

    def generate_quote(self, distance):

        if distance < 0:
            raise ValueError("Invalid distance!")

        total_price = self.strategy.calculate(distance)

        print("\n========== QUOTE ==========")
        print(f"Customer: {self.customer}")
        print(f"Vehicle: {self.vehicle}")
        print(f"Distance: {distance} km")
        print(f"Total price: R$ {total_price:.2f}")
        print("===========================")


def main():

    print("\n================================")
    print(" ROADSIDE ASSISTANCE SYSTEM")
    print("================================")

    customer = input("Customer name: ")
    vehicle = input("Vehicle model: ")

    print("\nChoose a service:")
    print("1 - Battery jump start")
    print("2 - Tire change")
    print("3 - Emergency fuel delivery")

    option = input("Enter your option: ")

    if option == "1":
        strategy = BatteryJumpStart()

    elif option == "2":
        strategy = TireChange()

    elif option == "3":
        strategy = EmergencyFuel()

    else:
        print("Invalid option!")
        return

    try:
        distance = float(
            input("Distance in kilometers: ").replace(",", ".")
        )

        quote = RoadsideAssistanceQuote(
            customer,
            vehicle,
            strategy
        )

        quote.generate_quote(distance)

    except ValueError as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
