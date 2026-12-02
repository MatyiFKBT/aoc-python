dataIn = open("Peti_Input.txt")
# fdataIn = open('C:/Users/bpr2bp/Documents/VSCode/AdvenOfYear_2025/Day5/Day5_Input.txt')
# fileContent = dataIn.read()

# SumOfJoltage = 0

# MaxLenght = 12
RangeList = []
ElementList = []

iRow = 0
SplitFound = False

for iLine in dataIn:
    # print(iLine.strip())
    iRow = iRow + 1
    if len(iLine) == 1:
        break
        # SplitFound = True
        # continue
    if SplitFound == False:
        newLine = iLine.strip()
        SplitNew = newLine.split("-")
        if len(RangeList) == 0:
            RangeList.append(newLine)
            MaxNum = int(SplitNew[1])
            MinNum = int(SplitNew[0])
        else:
            if MaxNum < int(SplitNew[1]):  # overwrite max
                MaxNum = int(SplitNew[1])
            if MinNum > int(SplitNew[0]):  # overwrite min
                MinNum = int(SplitNew[0])

            for iDx in range(len(RangeList)):
                SplitOld = RangeList[iDx].split("-")
                # SplitLine[0])
                if int(SplitNew[0]) == int(SplitOld[0]):
                    if newLine != RangeList[iDx]:
                        if int(SplitNew[1]) < int(SplitOld[1]):
                            RangeList[iDx] = SplitNew[0] + "-" + SplitOld[1]
                            break
                        elif int(SplitNew[1]) > int(SplitOld[1]):
                            RangeList[iDx] = SplitNew[0] + "-" + SplitNew[1]
                            break
                    else:
                        print("Range duplicate, not added twice:" + newLine)
                    break
                elif int(SplitOld[0]) > int(SplitNew[0]):
                    """"
                    if int(SplitOld[0]) <= int(SplitNew[1]):
                        if int(SplitOld[1]) > int(SplitNew[1]):
                            break
                        else:
                            RangeList[iDx] = SplitNew[0] + '-' + SplitOld[1] # extend range
                            break
                    else:
                    """
                    RangeList.insert(iDx, newLine)
                    break
                if iDx == len(RangeList) - 1:  # last iteration, but still not
                    RangeList.append(newLine)


print("Lenght of ranges: " + str(len(RangeList)))

ListFinal = []
iDx = 0
for iRange in RangeList:
    iDx = iDx + 1
    if iDx == 1:
        ListFinal.append(iRange)
        continue
    SplitCurrent = iRange.split("-")
    SplitPrevious = ListFinal[len(ListFinal) - 1].split("-")

    if (int(SplitCurrent[0]) > int(SplitPrevious[0])) and (
        int(SplitCurrent[0]) < int(SplitPrevious[1])
    ):
        ListFinal[len(ListFinal) - 1] = SplitPrevious[0] + "-" + SplitCurrent[1]
        continue
    elif (int(SplitCurrent[0]) == int(SplitPrevious[1])) or (
        int(SplitCurrent[0]) == int(SplitPrevious[1]) + 1
    ):
        ListFinal[len(ListFinal) - 1] = SplitPrevious[0] + "-" + SplitCurrent[1]
        continue
    elif (int(SplitPrevious[0]) < int(SplitCurrent[0])) and (
        int(SplitPrevious[1]) > int(SplitCurrent[1])
    ):
        continue
    else:
        ListFinal.append(iRange)
print("Lenght of final ranges: " + str(len(ListFinal)))

Sum = 0
# ParSum = []
# iDx = 0
for iRange in ListFinal:
    SplitNew = iRange.split("-")
    #   ParSum[iDx]
    #  iDx = iDx + 1
    Sum = Sum + int(SplitNew[1]) + 1 - int(SplitNew[0])

print([(int(x.split("-")[0]), int(x.split("-")[1])) for x in ListFinal])
print("All IDs: " + str(Sum))
