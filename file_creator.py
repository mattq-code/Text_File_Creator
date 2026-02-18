name = input("What's your name? \n")
color = input("What's your favoraite color? \n")
with open('example.txt', 'w') as file:
    file.write(f"{name} created this file\n")
    file.write(f"...and {color} is thier color!") 
