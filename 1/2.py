dial = 50
pw = 0
iterations = 0

with open("input.in") as inp:
    for line in inp:
        nothing = 0
        iterations = iterations +1
        #if iterations == 20:
            #break
        if line.startswith("L"):
            line = line.replace("L","")
            print("line:",line)
            dialtemp = dial - int(line)
            if dialtemp < 0:
                nothing = abs(dialtemp) // 100
                if dial != 0:
                    nothing = nothing +1
            dial = dialtemp % 100
            if dial < 0:
                dial = dial + 100

        elif line.startswith("R"):
            line = line.replace("R", "")
            print("line:",line)
            nothing = (dial + int(line)) // 100
            dial = (dial + int(line)) % 100
        print("0:",nothing)
        if dial == 0:
            pw = pw + 1
            nothing = nothing -1
        if nothing > 0:
            pw = pw + nothing
        print("dial", dial)
        print("pw:",pw)
        #print(dial)
#print(iterations)
print(pw)