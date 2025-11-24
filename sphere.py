import math

def surfaceArea(radius):
    return 4 * math.pi * radius * radius

def volume(radius):
    return (4/3) * math.pi * radius * radius * radius

def prompt():
    print("------------------------------------------------------------")
    print("PYTHON PROGRAM TO FIND THE VOLUME OF A SPHERE")
    print("------------------------------------------------------------")
    radius = float(input("Please Enter the radius: "))
    vol = volume(radius)
    print(f"Volume of Sphere = {vol:.2f}")

if __name__ == "__main__":
    prompt()
