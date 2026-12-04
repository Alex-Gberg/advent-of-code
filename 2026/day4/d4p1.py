count = 0
while True:
    try:
        barcode = [x for x in input().strip("?")]

        if len(barcode) <= 1:
            count += 1
            continue

        matching = True
        for length in range(1, len(barcode)):
            matching = True
            instr = barcode[:length]

            for pos in range(length, len(barcode), length):
                for l in range(length):
                    if pos + l >= len(barcode):
                        matching = True
                        break

                    if instr[l] == "?" and barcode[pos+l] != "?":
                        instr[l] = barcode[pos+l]
                        continue

                    if barcode[pos+l] == "?":
                        continue
                    
                    if instr[l] != barcode[pos+l]:
                        matching = False
                        break


                if not matching:
                    break

            if matching:
                count += len(instr)
                break

        if not matching:
            count += len(barcode)

    except EOFError:
        break

print(count)