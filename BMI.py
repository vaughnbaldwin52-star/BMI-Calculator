from unit_converter import convert


def prompt_positive_float(prompt):
    while True:
        try:
            value = float(input(prompt))
        except ValueError:
            print("Please enter a number.")
            continue

        if value <= 0:
            print("Please enter a value greater than zero.")
            continue

        return value


def calculate_bmi(height_feet, weight_pounds):
    height_in_meters = convert(height_feet, "ft", "m")
    weight_in_kilograms = convert(weight_pounds, "lb", "kg")
    return weight_in_kilograms / (height_in_meters**2)


def bmi_category(bmi):
    if bmi < 18.5:
        return "underweight"
    if bmi < 25:
        return "normal weight"
    if bmi < 30:
        return "overweight"
    return "obese"


def main():
    print("Welcome to the BMI Calculator")
    print("==========================================")
    name = input("enter your name:")
    height = prompt_positive_float("enter your height in feet:")
    weight = prompt_positive_float("enter your weight in pounds:")

    bmi = calculate_bmi(height, weight)
    print(f"{name} your BMI is {bmi:.2f}")
    print(f"You are {bmi_category(bmi)}")


if __name__ == "__main__":
    main()
