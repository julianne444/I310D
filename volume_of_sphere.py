Python 3.10.5 (v3.10.5:f377153967, Jun  6 2022, 12:36:10) [Clang 13.0.0 (clang-1300.0.29.30)] on darwin
Type "help", "copyright", "credits" or "license()" for more information.
def volume_of_sphere(radius):
    pi = 3.14
    area = pi * radius * radius * radius * (4/3)
    return volume

radius1 = 30
area1 = volume_of_sphere(radius1)
print(f"The volume of sphere with radius {radius1} is: {area1}")

radius2 = 40
area2 = volume_of_sphere(radius2)
print(f"The volume of sphere with radius {radius2} is: {area2}")
