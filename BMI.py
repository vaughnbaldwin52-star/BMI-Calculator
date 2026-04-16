print("Welcome to the BMI Calculator")
print("==========================================")
name=input("enter your name:") #allows user to enter their name
height=float(input("enter your height in feet:")) #allows user to enter their height
weight=float(input("enter your weight in pounds:")) #allows user to enter their weight
height_in_meters=height*0.3048 #converts height to meters
weight_in_kilograms=weight*0.453592 #converts weight to kilograms
bmi=weight_in_kilograms/(height_in_meters**2) #calculates
print(f"{name} your BMI is {bmi:.2f}") #prints BMI to 2 decimal places
if bmi<18.5:
    print("You are underweight")
elif bmi<25:
    print("You are normal weight")
elif bmi<30:
    print("You are overweight")
else:
    print("You are obese")
