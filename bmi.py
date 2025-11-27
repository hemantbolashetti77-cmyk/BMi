import sys

if len(sys.argv) == 3:
    script_name = sys.argv[0]
    weight = float(sys.argv[1])
    height = float(sys.argv[2])
else:
    print("No input given - Using default values")
    script_name = sys.argv[0]
    weight = 70    
    height = 1.75   

bmi = weight / (height * height)

print("Script Name:", script_name)
print("Weight (kg):", weight)
print("Height (m):", height)
print("BMI:", round(bmi, 2))
