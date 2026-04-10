correct_username_rbh = "admin"
correct_password_rbh = "1234"
attempts_rbh = 0

while attempts_rbh < 3:
    userName_rbh = input("Enter username: ")
    password_rbh = input("Enter password: ")
    
    if userName_rbh == correct_username_rbh and password_rbh == correct_password_rbh:
        print("Login Successful")
        break
    else:
        print("Invalid Credentials")
        attempts_rbh += 1

if attempts_rbh == 3:
    print("Account Locked")
