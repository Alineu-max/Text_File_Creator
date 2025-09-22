name = input("What's your name? \n")
color = input("What's your color? \n")
with open('example.txt', 'w') as file:
    file.write(f"{name} who like {color} created this file")