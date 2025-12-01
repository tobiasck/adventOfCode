dial = 50
pw = 0
#iterations = 0

with open("input.in") as inp:
    for line in inp:
        #iterations = iterations +1
        #if iterations == 4:
         #   break
        if line.startswith("L"):
            line = line.replace("L","")
            #print(line)
            dial = ((dial - int(line)) % 100 )
            if dial < 0:
                dial = dial + 100
        elif line.startswith("R"):
            line = line.replace("R", "")
            #print(line)
            dial = (dial + int(line)) % 100
        if dial == 0:
            pw = pw + 1
        #print(dial)
#print(iterations)
print(pw)