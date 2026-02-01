#fuel consumption calculator
Fuel = int(input("Enter fuel consumed in liters: "))
distance = int(input("Enter distance traveled in kilometers: "))
consumption = (Fuel / distance) * 100
print (f"fuel consumption is : {consumption:.2f} liters per 100 km")