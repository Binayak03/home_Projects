from cryptography.fernet import Fernet
         
'''def view():
    with open('passwords.txt', 'r') as f:
        for line in f.readlines():
            line = line.rstrip()  # remove newline
            user, passw = line.split('|')  # split by |
            print("username:", user, "| password:", passw)'''


def load_key():
    file=  open("key.key", "rb")
    key = file.read()
    file.close()
    return key



master_pwd = input("what is the master password? ")
key = load_key() +master_pwd.encode()
fer = Fernet(key)
def write_key():
    key = Fernet.generate_key()
    with open("key.key", "wb" ) as key_file:
        key_file.write(key)


def view():
    with open('passwords.txt', 'r') as f:
        for line in f.readlines():
            line = line.rstrip()  # remove newline
            user, passw = line.split('|')  # split by |
            print("username:", user, "| password:", fer.decrypt(passw.encode()).decode())

def add():
    name = input("Account Name: ")
    pwd = input("Password: ")

    with open('passwords.txt', 'a') as f:
        f.write(name + "|" + fer.encrypt(pwd.encode()).decode() + "\n")



while True:
    mode = input("Would you like to add or view passwords (add/view)? Press Q to quit: ").lower()

    if mode == 'view':
        view()
    elif mode == 'add':
        add()
    elif mode == 'q':
        break
    else:
        print("Invalid mode.")
        continue
