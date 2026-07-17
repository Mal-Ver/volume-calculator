import math

# Defining functions calculating volume
def volume_cube(side):
    return side ** 3

def volume_cuboid(length, width, height):
    return length * width * height

def volume_cylinder(radius, height):
    return math.pi * radius ** 2 * height

def main():
    # Start a loop that runs forever until the user decides to exit
    while True:

        # Print menu (Cube, Cuboid, Cylinder, Exit)

        print("Volume Calculator Menu:")
        print("Press 1 for Cube")
        print("Press 2 for Cuboid")
        print("Press 3 for Cylinder")
        print("Press 4 to Exit")

        # Ask the user to select an option from the menu

        choice = input("Please select an option (1-4): ")

        # Calculating logic based on user's choice
        if choice == '1':
            while True:
                # User input including safety measure (try-except) in case of invalid value
                try:
                    side = float(input("Enter the length of the side of the cube: "))
                    volume = volume_cube(side)
                    print(f"The volume of the cube is: {volume}\n")
                    break
                except ValueError:
                    print("Invalid input. Please enter a numeric value for the side length.\n")
        elif choice == '2':
            try:
                length = float(input("Enter the length of the cuboid: "))
                width = float(input("Enter the width of the cuboid: "))
                height = float(input("Enter the height of the cuboid: "))
                volume = volume_cuboid(length, width, height)
                print(f"The volume of the cuboid is: {volume}\n")
            except ValueError:
                print("Invalid input. Please enter numeric values for the dimensions.\n")
        elif choice == '3':
            try:
                radius = float(input("Enter the radius of the cylinder: "))
                height = float(input("Enter the height of the cylinder: "))
                volume = volume_cylinder(radius, height)
                print(f"The volume of the cylinder is: {volume}\n")
            except ValueError:
                print("Invalid input. Please enter numeric values for the dimensions.\n")
        elif choice == '4':
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid option, try again.")
main()