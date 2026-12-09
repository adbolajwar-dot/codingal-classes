# create class
class IOString():

    # constuctor to set defualy value
    def __init__(self):
        self.str1=""

    # function to get input from user
    def get_String(self):
        self.str1=input("Enter a string: ")

    # function to print string in uppercase
    def print_String(self):
        print("Result is :", self.str1.upper())

# Object creation
strl1 = IOString()

# Call functions
strl1.get_String()
strl1.print_String()

