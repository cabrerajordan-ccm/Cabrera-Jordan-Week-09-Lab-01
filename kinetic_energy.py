#Student name:Jordan Cabrera
#Course number:cmp131
#Week number:09
#Lab number:1
#Assignment title:kinetic energy
def kineticEnergy(mass,velocity):
    energy= 0.5*mass*velocity**2
    return energy
def main():
    print("Kinetic Energy Calculator")
    mass=float(input("Enter the object weight in kilograms:"))
    velocity=float(input("Enter the object speed in meters per second:"))
    if mass<0 or velocity<0:
        print("Error: Values cannot be negative")
    else: energy= kineticEnergy(mass, velocity)
    print("Mass:",mass,"kg")
    print("velocity:",velocity,"m/s")
    print(f"kineticEnergy:{energy:.2f}joules")
main()