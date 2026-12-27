##file and folder handling project 
from pathlib import Path
import os

def create_folder():
    name= input("tell the name of your folder:->")
    p=Path(name)
    if p.exists():
        print("folder name already exists,try again")
        create_folder()
    else:
        p.mkdir()
        print("new folder created successfully")

def read_folder():
    p=Path("")
    items=list(p.rglog("*"))
    #to show only folder 
"""     for i in items:
        i=str(i)
        for j in i:
            if j==".":
                break
            else:
                print(i) """
    #to show both file and folder 
"""     for i in range(len(items)):
        print(f"{i+1}: {items[i]}") """

def update_folder():
    read_folder()
    name= input("which folder you want to update:-")
    old_p=Path(name)

    if old_p.exists():
        new_name= input("enter your new folder name:-> ")
        new_p=Path(new_name)
        old_p.rename(new_p)
        print(" update successfully ")

    else:
        print("name does not exist, try again!")
        update_folder()

def delete_folder():
    read_folder()
    name=input("name the folder you want to delete")
    p=Path(name)
    if  not p.exists():
        print("folder name doesn't dexists,try again")
        delete_folder()
    else:
        p.rmdir()
        print("folder delete successfully!")

def create_file():
    name= input("tell your file name with extension")
    p=Path(name)
    if p.exists() and p.is_file():
        print("file name already exists please try again")
        create_file()
    else:
        with open(p,"x") as fs:
            data=input("what do you want to write:->")
            fs.write(data)
            print("file name successfully")

def read_file():
    items=read_folder()
    for  i in items:
        p=Path(i)
        if p.is_file():
            print(i)

    name= input("which file you want to read:->")
    p=Path(name)
    if p.exists() and p.is_file():
        with open(p,"r") as fs:
            data=fs.read()
            print("\n\n\nyour file content is\n\n\n")
            print(data)
    else:
        print("no such file exists please try again")
        read_file()

def update_file():
    items=read_folder()
    for i in items:
        p=Path(i)
        if p.is_file():
            print(i)

    name =input("tell your file name:->")
    p=Path(name)
    if p.exists() and p.is_file():
    print("choose one option")
    print("press 1 to change the name  ")
    print("press 2 to owerwrite teh file content ")
    print("press 3 to append new content")

    res= int(input("tell your response:->"))
    if res==1 :
        new_name=input("tell your new name with extension")
        new_p= Path(new_name)
        p.rename(new_p)
        print("file name changes succcessfully")

    elif res==2:
        with open(p,"w") as fs:
            data =input("what do you want to overwrite:->")
            fs.write(data)
            print("overwritten successfully")

    else:
        with open(p,"a") as fs:
            data = input("what do you want to append:->")
            fs.write(data)
            print("appended successfully")


def delete_file():
    items=read_folder()
    for  i in items:
        p=Path(i)
        if p.is_file():
            print(i)

        name =input("tell your file name with extension:->")
        p=Path(name)
        if p.exists() and p.is_file():
            os.remove(p)
        else:
            print("no such file exists please try again ")
            delete_file()
        




    
    
    






print("press 1- for creating a folder")
print("press 2- for reading a folder ")
print("press 3- for updating a folder")
print("press 4- for deleting a file")
print("press 5- for creating a file")
print("press 6- for reading a file")
print("press 7- for updating a file")
print("press 8- for deleting a file")

res =int(input("tell your response"))

if res== 1:
    create_folder()

if res==2:
    read_folder()

if res==3:
    update_folder()

if res==4:
    delete_folder()

if res==5:
    create_file()

if res == 6:
    read_file()

if res== 7:
    update_file()

if res == 8:
    delete_file()







