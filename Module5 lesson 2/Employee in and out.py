# Create Class
class Employee:

    # Initializing 
    def __init__(self):
        print('Employee hired')

    # Calling destructor 
    def __del__(self):
        print("Employee fired")

def Create_obj():
    print('Making Object')
    obj = Employee()
    print('Function end...')
    return obj

print('Calling Create-obj() function...')
obj = Create_obj()
print('Program End...')