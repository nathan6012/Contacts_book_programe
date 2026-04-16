# Contasts local db 
# aim is to keep names and contacts of users in file system json and csv ,allowing to add and delete there contact information 
import time
import json # json verson
import csv  # csv verson

contacts = {
  
}# name,number,email

# Logic 
def add_contact():
  global contasts
  number = None
  name = input("Name: ")

  try:
      number = int(input("Number: "))
  except ValueError as e:
      print("Invalid Digit in number")
  
  email= input("Email: ")
  contacts[name]={
    "contact_number":number,
    "email":email
  }
  return contacts
  

def delete_contact():
  global contasts
  
  delete = input("Enter contact name: ")
  if delete in contacts:
    del contacts[delete]
    
  return contacts  

def show_contact():
  global contacts
  print(f" Contacts Book  {contacts}" )
  

def save_contact(): # json and csv 
  global contacts
  
  try:
    with open("contacts.json","w",encoding="utf-8") as f:
      json.dump(contacts,f,indent=3)
  except OSError as e:# catch both errors 
      print("File Error permission or not found ")
  else:    
      print("Contacts saved to json ")
 # save data to csv   
  try:
    with open("contacts.csv","w",encoding="utf-8",newline="") as f1:
      if contacts:
        fieldnames = list(next(iter(contacts.values())).keys())
        writer = csv.DictWriter(f1, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(contacts.values())
      else:
        print("Contacts dictionary is empty, skipping CSV save.")
  except csv.Error as e:
      print("Error read/creating csv file")
  else:  
      print("Contacts saved to csv if dict was nit empty ")
        

while True:
  print()
  print("Contact Book\n".upper())
  options = input("""  A - add contact,
  B - Delete contact,
  C - show contact book,
  D - Save Contact
  X - to exit app :  """)
  print("________________________________\n")
  
  if options =="A" or options=="a":
    add_contact()
  elif options =="B" or options=="b":
    delete_contact()
  elif options =="C" or options=="c":
    show_contact()
   #Storage and exit  
  elif options == "D" or options=="d":
    save_contact()
    #Code Kill/End 
  elif options =="X" or options=="x":
    print("Exiting")
    time.sleep(1)
    break
    exit()
  else:
    print("Invalid Input")
  # i use Ai tools and Developer knowledge to
  #speed up code production and Bug fixes
  #Thank You 
