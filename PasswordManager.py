pwd = input("What is master password? :")

trys = 0
while trys < 3:
    pwd = input("What is master password? :")
    if pwd == "PUSHKAR1234":
        break
    else:
        print("Incorrect password")
        trys += 1

if trys == 3:
    print("Too many attempts, for security reasons we are closing application")
    exit()

#is_working = True
def add(add_pass):
    password.append(add_pass)

def remove(index):
    del password[index]
def view():
    print("Here are your saved passwords:")
    count = 1
    for p  in password:
        print(f"{count} -> {p}")
        count += 1

password = []
is_running = True
while is_running:
    print("-------------WELCOME TO THE PASSWORD MANAGER-------------")
    action = input("Would you like to add or view or delete the password?(add/view/remove).Press q to quit.").lower()
    if action == "q":
        is_running = False
    elif action == "add":
        print("---------------------------------------------------------")
        add_pass= input("Enter the new password : ")
        add(add_pass)
    elif action == "view":
        view()
    elif action == "remove":
        index = int(input("Enter the index of the password you wish to remove : "))
        remove(index)
        print(f"Password removed : {password[index]}")
        print(f"Here are your saved passwords:")
        view()
