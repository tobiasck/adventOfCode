result = 0


with open ("input.in") as file:
    for line in file:
        ranges = line.split(",")
        for item in ranges:
            ids = item.split("-")
            #print(ids)

            input1 = int(ids[0])
            input2 = int(ids[1])

            while input1 < (input2 + 1):
                h = input1
                k = ""
                fulllength = len(str(h))
                i = 0
                c = ""
                j = ""
                #print("iterations", iterations)
                for char in str(h):
                    c = str(c) + char
                    k = c
                    #print("char", c)
                    #print(j)
                    #print("c und input", c, input1)
                    if str(c) == str(input1):
                        break
                    while len(str(input1)) > len(str(j)):
                        #print("in schleife", len(str(input1)), len(str(j)))
                        j = j + k
                        #print("j", j)
                    #print("jenmde", j, input1)
                    if int(j) == int(input1):
                        result = result + int(j)
                        #print("jackpot")
                    j = " "
                input1 = input1 + 1

print("result",result)