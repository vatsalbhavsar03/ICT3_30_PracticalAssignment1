import pandas as pd
import numpy as np


class Car:
    def __init__(self, brand, model, year, price, engine_type, mileage, color):
        self.brand = brand
        self.model = model
        self.year = year
        self.price = price
        self.engine_type = engine_type
        self.mileage = mileage  # in km/l
        self.color = color

    def to_dict(self):
        """Convert Car object to dictionary for DataFrame storage."""
        return {
            'Brand': self.brand,
            'Model': self.model,
            'Year': self.year,
            'Price': self.price,
            'Engine': self.engine_type,
            'Mileage (km/l)': self.mileage,
            'Color': self.color
        }


class Showroom:
    def __init__(self):
        self.inventory = []  # list of Car objects

    def add_car(self, car):
        """Add a car to inventory."""
        self.inventory.append(car)
        print(f"\n✅ {car.brand} {car.model} added to showroom.")

    def view_inventory(self):
        """Display all available cars."""
        if not self.inventory:
            print("\n🚫 No cars available in the showroom.")
            return

        df = pd.DataFrame([car.to_dict() for car in self.inventory])
        print("\n🚗 Available Cars in Showroom:")
        print(df)

    def display_car_details(self, brand, model):
        """Display detailed info about a specific car."""
        found = False
        for car in self.inventory:
            if car.brand.lower() == brand.lower() and car.model.lower() == model.lower():
                print("\n🔍 Car Details:")
                for k, v in car.to_dict().items():
                    print(f"{k}: {v}")
                found = True
                break

        if not found:
            print(f"\n❌ {brand} {model} not found in showroom.")

    def sell_car(self, brand, model):
        """Sell a car (remove from inventory)."""
        for i, car in enumerate(self.inventory):
            if car.brand.lower() == brand.lower() and car.model.lower() == model.lower():
                sold_price = car.price + np.random.randint(-20000, 20000)
                print(f"\n💰 Sold {car.brand} {car.model} for ₹{sold_price}")
                del self.inventory[i]
                return
        print(f"\n❌ {brand} {model} not found in inventory.")

    def buy_car(self):
        """Buy a car (add to inventory) with user input and exception handling."""
        try:
            print("\n📝 Enter car details to add to showroom:")
            brand = input("Brand: ")
            model = input("Model: ")
            year = int(input("Year: "))
            price = float(input("Price: ₹"))
            engine_type = input("Engine Type (Petrol/Diesel/Electric): ")
            mileage = float(input("Mileage (km/l): "))
            color = input("Color: ")

            new_car = Car(brand, model, year, price, engine_type, mileage, color)
            self.add_car(new_car)

        except ValueError as e:
            print("\n🚫 Invalid input. Please enter numeric values for year, price, and mileage.")
            print(f"Error: {e}")


# -------------------------------
# 🏁 MAIN PROGRAM
# -------------------------------
def main():
    showroom = Showroom()

    # Preload some cars
    preload_cars = [
        Car("Toyota", "Camry", 2021, 3200000, "Petrol", 16.5, "White"),
        Car("Tesla", "Model 3", 2022, 4500000, "Electric", 0, "Black"),
        Car("Ford", "Mustang", 2020, 5500000, "Petrol", 12.0, "Red"),
        Car("Hyundai", "Creta", 2023, 1800000, "Diesel", 20.8, "Grey")
    ]

    for car in preload_cars:
        showroom.add_car(car)

    while True:
        print("\n--- 🚘 Car Showroom Menu ---")
        print("1. View available cars")
        print("2. Display car details")
        print("3. Sell a car")
        print("4. Buy a car (Add to inventory)")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            showroom.view_inventory()
        elif choice == '2':
            brand = input("Enter car brand: ")
            model = input("Enter car model: ")
            showroom.display_car_details(brand, model)
        elif choice == '3':
            brand = input("Enter car brand to sell: ")
            model = input("Enter car model to sell: ")
            showroom.sell_car(brand, model)
        elif choice == '4':
            showroom.buy_car()
        elif choice == '5':
            print("\n👋 Exiting showroom. Goodbye!")
            break
        else:
            print("\n❗ Invalid choice. Please select from 1 to 5.")


# Entry point
if __name__ == "__main__":
    main()
