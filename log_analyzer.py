with open("sample.log", "r") as file:
    lines = file.readlines()

count=0

for line in lines:
    if "Error" in line:
        print(line.strip())
        count+=1
print(f"Total number of lines containing 'Error': {count}")