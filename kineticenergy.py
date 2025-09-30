#kinetic energy (KE) = 0.5 * mass * velocity^2
mass = float(input("Enter the mass (in kilograms):"))
velocity = float(input("Enter the velocity (m/s):"))
kinetic_energy = 0.5 * mass * velocity ** 2
message = f"La energía cinetica es de {kinetic_energy} Julios"
print(message)
