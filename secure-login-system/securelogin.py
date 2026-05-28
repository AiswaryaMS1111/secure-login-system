import bcrypt

users = {}

print("===== SECURE LOGIN SYSTEM =====")

username = input("\nCreate Username: ")
password = input("Create Password: ")

password_bytes = password.encode('utf-8')

hashed_password = bcrypt.hashpw(password_bytes, bcrypt.gensalt())

users[username] = hashed_password

print("\n✅ Registration Successful!")
print("\n===== LOGIN =====")

login_username = input("Enter Username: ")
login_password = input("Enter Password: ")

if login_username in users:

    stored_password = users[login_username]

    
    if bcrypt.checkpw(login_password.encode('utf-8'), stored_password):
        print("\n✅ Login Successful!")
    else:
        print("\n❌ Incorrect Password")

else:
    print("\n❌ User Not Found")