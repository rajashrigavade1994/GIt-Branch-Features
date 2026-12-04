#login page 
print("Welcome to the login page ")
username = input("Enter your username: ")
password = input("Enter your password: ")
if username == "admin" and password == "password123":
    print("Login successful!")
else:
    print("Invalid username or password. Please try again.")
    print("You enterd {} as username and {} as password".format(username, password))


