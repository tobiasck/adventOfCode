ergebnis = 0


with open ("input.in") as file:
    for line in file:
        ranges = line.split(",")
        for item in ranges:
            ids = item.split("-")
            #print(ids)

            input1 = int(ids[0])
            input2 = int(ids[1])

            while input1 <= (input2 + 1):
                h = input1
                k = ""
                length = (len(str(h)))//2
                #print("length:",length)
                if h > 10:
                    for char in str(h):
                        k = str(k) + str(char)
                        #print("K",k)
                        length = length -1
                        if length == 0:
                            break
                    if input1 == int(str(k)+str(k)):
                        ergebnis = ergebnis + input1
                        print("ergebnis",ergebnis)
                input1 = input1 + 1