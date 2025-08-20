try:
    file_name = input("Enter the name of the file: ")
    with open(file_name, "r") as file:
        data= file.read()
        print("\n",data)
except FileNotFoundError:
    print(f"\nError: The file '{file_name}' does not exist. Please check the file name or confirm that file exixts")
except IOError:
    print(f"\nError: An error occurred while reading the file '{file_name}'. Please check the file name")