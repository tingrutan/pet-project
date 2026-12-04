from pathlib import Path

user_input = input ('Enter some text:')
# Resolve sample.txt relative to this script, not the current working directory
file_path = Path(__file__).parent / 'sample.txt'

with open(file_path) as file:
    content = file.read()

with open('user_file.txt','w') as file:
    file.write(user_input)

print("File Content : ")
print(content)
print ("Done")