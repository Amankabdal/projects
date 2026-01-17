# secret messege encryption and decryption

#Excercise:4 secret code language
import random

random_char=["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
random.shuffle(random_char)
encryption_text=input("enter secret info. ")

##encoding
sec1=encryption_text.split() #split the string into list of words
encrypted_word=[] #store encrypted words here in this empty list

for secret in sec1:
    secret=list(secret)  #convert string to list
    if len(secret)<3:
                
        secret.reverse() 
        print(secret)

    else:
        secret.append(secret[0])
        secret.remove(secret[0])
        secret.append(random_char[1])
        secret.append(random_char[2])
        secret.append(random_char[3])
        secret.insert(0,random_char[4])
        secret.insert(0,random_char[5])
        secret.insert(0,random_char[6])
        print(secret)

    encrypted_word.append("".join(secret))  #convert list to string

# print(secret)
code=" ".join(encrypted_word)  #convert list to string
print(code)



#decryption
print("\n\n\nenter teh secret code to decypher secret message")
decryption_text=input("\n\n\n\nenter the secret code : ")
sec2=decryption_text.split()
decrypted_word=[]




for dec in sec2:
        dec=list(dec)
        if len(dec)<3:    
            dec.reverse() 
            print(dec)

        else: 
            # dec.remove(dec[0])
            # dec.remove(dec[0])
            # dec.remove(dec[0])
            # dec.remove(dec[-1])
            # dec.remove(dec[-1])
            # dec.remove(dec[-1])
            # dec.insert(0,dec[-1])
            # dec.remove(dec[-1])

            del dec[0]  #by this it will remove first occurence but above method "remove" delete at any occurence
            del dec[0]
            del dec[0]
            del dec[-1]
            del dec[-1]
            del dec[-1]
            dec.insert(0,dec[-1])
            del dec[-1]  
            print(dec)

        decrypted_word.append("".join(dec))  #convert list to string


decode=" ".join(decrypted_word)
print(decode)
