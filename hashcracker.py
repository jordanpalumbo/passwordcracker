import hashlib #This allows for hashing of plaintext passwords

def hashCrack(md5_value):
    try:
        file = open("milw0rm-dictionary.txt", "r") #Password list found on GitHub: https://github.com/danielmiessler/SecLists/blob/master/Passwords/Cracked-Hashes/milw0rm-dictionary.txt

    except FileNotFoundError:
        print("This file cannot be found.")
        quit()
#Loops through all passwords in file
    for password in file:
        encoding = password.encode("UTF-8")
        digest = hashlib.md5(encoding.strip()).hexdigest() #Converts plaintext password to MD5 hash through algorithm
        if digest == md5_value:
            print("Password Found: " + password)



if __name__ == "__main__":
    md5_value = input("Enter MD5 hash here: ")
    hashCrack(md5_value)