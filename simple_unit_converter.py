def meter_to_feet(amount):
    converted = amount * 3.37
    print(f" {amount} meter is {converted} feet")

def feet_to_meter(amount):
    converted = amount * 1/3.37
    print(f"{amount} feet is {converted:.2f} meter")
def celsius_to_fahrenheit(amount):
    converted = (amount * 9/5) +32
    print(f"{amount} celsius is {converted:.2f} fahrenheit")

def fahrenheit_to_celsius(amount):
    converted = (amount -32) *5/9

    print(f"{amount} fahrenheit is {converted:.2f} celsius")


def main():
    is_running = True
    while is_running:

        print(" ***  welcome to the converter  ****")

        unit = input(""" what do you want to convert today ? 
        1, meter_to_feet 
        2, feet_to_meter
        3, celsius_to_fahrenheit
        4, fahrenheit_to_celsius
        5, exit
        
        just put the number assigned to it. (1,2,3,4,5) """)

        set = ["1","2","3","4"]

        if unit not in set:
            print("please make your input either '1', '2','3', '4' ")
            continue


        amount = int(input("enter the amount: "))

        if unit == "1":
          meter_to_feet(amount)
        elif unit == "2":
          feet_to_meter(amount)
        elif unit == "3":
            celsius_to_fahrenheit(amount)
        elif unit == "4":
            fahrenheit_to_celsius(amount)
        elif unit == "5":
            is_running = False
        repeat = input(" Enter Y to continue, or any other to stop.")

        if not repeat == "Y" or repeat == "y":
            is_running = False

main()