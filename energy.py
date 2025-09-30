#e = m * c ** 2
c = 3 * 10 ** 8 #m/s
mass = float(input("Enter the mass in kgs:"))
energy = mass * c ** 2
message = f"La energía es de {energy} Julios"
print(message)