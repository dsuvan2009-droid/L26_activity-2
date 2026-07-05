class employee:
    def __init__(self):
        print("Employee created")
    def __del__(self):
        print("Destructor called, Employee deleted.")
   
def create_object():
    print("Creating employee object...")
    obj = employee()
    print("Employee object created.")
    return obj

print("calling create_object() method...")
obj = create_object()
print("Program execution completed.")