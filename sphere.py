# inspiration code for Python Unit Testing Project
import math

def surfaceArea(radius: float):
    return 4 * math.pi * (radius ** 2)

def volume(radius: float):
    return (4.0/3.0) * math.pi * (radius ** 3)

def prompt():
    print()
    print("------------------------------------------------------------")
    print("PYTHON PROGRAM TO FIND THE VOLUME OF A SPHERE")
    print("------------------------------------------------------------")
    radius = int(input("Please Enter the radius :"))
    vol = volume(radius)
    area = surfaceArea(radius)
    print(f"\n For Radius {radius}")
    print(f" Volume = {vol}")
    print(f" Surface Area = {area}")
if __name__ == '__main__':
    prompt()
