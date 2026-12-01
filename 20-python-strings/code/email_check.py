email = input("Enter your email: ")
if email.count("@") == 1 and email.count(".") >= 1:
    print(f"{email} is a valid email")
else:
    print(f"{email} is not a valid email")

# Output (input: tom@example.com):
# Enter your email: tom@example.com
# tom@example.com is a valid email
