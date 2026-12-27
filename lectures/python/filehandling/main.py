"""  # creating a file
1.mode-x -> creates a file
2. mode -w -> creates a file and you can write inside that file  
3. mode -a -> appennd the text in file
4. mode -r -> to read/search a file
# open("diwali.txt","x")  # if file created already  then it show error if we run next time
file =open("navratri.txt","w") 
file.write("garba khelo boht khelo din raat khelo") # overwrite 
file= open("navratri.txt","a")
file.write("\n presentation achi rakho ho jayega na ")  

# deleting a file 
from pathlib import Path
import os
p=Path("navratri.txt")
os.remove(p)

# way of closing a file
file.close()
 """
#another way of opening and working with a file
with open ("diwali.txt","a") as fs:
    fs.write("hello how are you ")



