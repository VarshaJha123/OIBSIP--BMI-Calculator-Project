# Project Name : BMI Calculator
# Created by   : Varsha Jha
# Internship   : Oasis Infobyte

import math   # Used for mathematical operations like power and rounding

print("=========================================")
print("        💪 BMI CALCULATOR 💪")
print("=========================================\n")

print("Welcome! This program will help you find your Body Mass Index (BMI).")
print("It will also tell you your health category based on your BMI value.\n")

# Main loop — allows user to calculate again if they want
while True:
    try:
        # Asking the user to enter weight
        weight_input = input("Enter your weight (in kilograms): ").lower()
        weight_input = weight_input.replace("kg", "").strip()
        weight = float(weight_input)

        # Asking user which height unit they want to use
        height_type = input("Do you want to enter height in (M)eters or (C)entimeters? ").strip().lower()

        # Taking height based on user's choice
        if height_type == 'm':
            height_input = input("Enter your height (in meters): ").lower()
            height_input = height_input.replace("m", "").strip()
            height = float(height_input)

        elif height_type == 'c':
            height_input = input("Enter your height (in centimeters): ").lower()
            height_input = height_input.replace("cm", "").strip()
            height_cm = float(height_input)
            height = height_cm / 100  # converting cm to meters

        else:
            print("❌ Invalid choice! Please enter 'M' or 'C' next time.\n")
            continue

        # Calculating BMI using the math module
        bmi = weight / math.pow(height, 2)
        bmi = round(bmi, 2)

        print("\n-----------------------------------------")
        print(f"Your BMI is: {bmi}")

        # Checking BMI category using if-elif conditions
        if bmi < 16:
            print("Category: Severe Thinness 😔")
            print("Tip: You are underweight. Eat healthy and gain some weight.")
        elif 16 <= bmi < 17:
            print("Category: Moderate Thinness 😕")
            print("Tip: Take a balanced diet and consult a doctor if needed.")
        elif 17 <= bmi < 18.5:
            print("Category: Mild Thinness 😐")
            print("Tip: Add more nutritious food to your meals.")
        elif 18.5 <= bmi < 24.9:
            print("Category: Normal 😊")
            print("Tip: Great! Keep maintaining your healthy lifestyle.")
        elif 25 <= bmi < 29.9:
            print("Category: Overweight 😬")
            print("Tip: Do regular exercise and avoid junk food.")
        elif 30 <= bmi < 34.9:
            print("Category: Obese (Class 1) 😟")
            print("Tip: Start physical activity and follow a healthy diet plan.")
        elif 35 <= bmi < 39.9:
            print("Category: Obese (Class 2) 😨")
            print("Tip: Please take medical help and control your eating habits.")
        else:
            print("Category: Extremely Obese (Class 3) 😱")
            print("Tip: Immediate medical attention is needed.")

        print("-----------------------------------------")
        print("Thank you for using the BMI Calculator ❤")
        print("-----------------------------------------")

        # Asking again — only accepts "yes" or "no"
        while True:
            again = input("\nWould you like to calculate BMI again? (yes/no): ").strip().lower()
            if again == "yes":
                print("\nRestarting BMI Calculator...\n")
                break
            elif again == "no":
                print("\nGoodbye! Stay healthy and take care 🌸")
                print("Thanks for using the BMI Calculator 💪")
                print("=========================================")
                exit()
            else:
                print("⚠ Invalid input! Please type 'yes' or 'no'.\n")

    # Handling possible errors
    except ValueError:
        print("\n⚠ Please enter valid numbers only!\n")
    except ZeroDivisionError:
        print("\n⚠ Height cannot be zero. Please enter a valid number.\n")
    except Exception as e:
        print("\n⚠ Unexpected error occurred:", e, "\n")