# a login loop: keep asking until one of the three accounts matches
while True:
    username = input("Username: ")
    password = input("Password: ")
    if username == "" or password == "":
        print("Username and password can't be empty.")
        continue   # skip the checks below, start the next round
    if username == "admin" and password == "666888":
        print("Login successful. Welcome back!")
        break      # leave the loop: the program ends
    elif username == "alice" and password == "123456":
        print("Login successful. Welcome back!")
        break
    elif username == "tom" and password == "888666":
        print("Login successful. Welcome back!")
        break
    else:
        print("Wrong username or password. Try again.")

# Output (input: admin | 1234 | admin |  | admin | 666888):
# Username: admin
# Password: 1234
# Wrong username or password. Try again.
# Username: admin
# Password:
# Username and password can't be empty.
# Username: admin
# Password: 666888
# Login successful. Welcome back!
