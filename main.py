from utils import dealercard, playercard, totalcards, highestcard, frequencylist, findflush, multifind, findfullhouse, \
    printresult
from openpyxl import *
from openpyxl.styles import PatternFill
import math

scores = []

def pokermon():
    result = [99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99]
    total = []
    dealer = []
    pone = []
    dealed = []
    deck = []
    templist = []
    tempwhole = []
    reslist = []
    twomatch = []
    flushlist = []

    dealercard(dealer, dealed, deck)
    playercard(pone, dealer, deck)
    totalcards(total, pone, dealer)

    highestcard(total, templist, tempwhole, result)
    frequencylist(reslist, templist)
    tehocop = tempwhole.copy()
    findflush(tehocop, result, templist)
    multifind(reslist, result, twomatch, templist, flushlist, total)
    findfullhouse(result, twomatch, reslist)

    score = result[0]

    card1 = total[5] % 100
    card2 = total[6] % 100

    for x in range(1, 9):
        if result[x] != 99:
            if result[x] == card1 or result[x] == card2 or card1 == card2:
                score += 10 ** (x / 4) + result[x]

    if result[9] != 99:
        score += 10 ** 2 + result[9] * 2 + result[10]

    n1 = total[5] % 100
    n2 = total[6] % 100
    if n1 >= n2:
        scores.append(n1)
        scores.append(n2)
    else:
        scores.append(n2)
        scores.append(n1)
    scores.append(score)
    # print(f'player = {total[5]}, {total[6]}\n'
    #       f'dealer = {total[0]}, {total[1]}, {total[2]}, {total[3]}, {total[4]}\n')
    # printresult(result)  # print result in text
    # print(score)


turns = 100000

for y in range(turns):
    print(f'turn: {y}')
    pokermon()

# write raw data
destin = 'C:/Users/jeroe/Desktop/Pokermonstats.xlsx'
wb = load_workbook(filename=destin)

beta = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M']
sheet = wb.get_sheet_by_name('Sheet1')

def writegraph(towrite):
    for x in range(turns):
        sc1 = towrite[x * 3]
        coor1 = beta[sc1]
        sc2 = towrite[x * 3 + 1] + 1
        coor2 = str(sc2)
        writecoor = coor1 + coor2

        prev = sheet.cell(sc2, sc1 + 1).value
        if prev == None:
            prev = 0
        tot = towrite[x * 3 + 2] + prev
        sheet[writecoor] = tot


        coor3 = sc2 + 15
        wcoortwo = coor1 + str(coor3)

        value = sheet.cell(coor3, sc1 + 1).value
        if value == None:
            value = 1
        else:
            value += 1
        sheet[wcoortwo] = value

    wb.save(filename=destin)


def writeaverage():
    for x in range(1,14):
        for y in range(1,14):
            value1 = sheet.cell(x, y).value
            value2 = sheet.cell(x + 15, y).value
            if value1 != None:
                coor = beta[y - 1] + str(x + 30)
                totval = int(math.sqrt(value1 / value2))
                sheet[coor] = totval

                def rgb_to_hex(r, g, b):
                    return ('{:X}{:X}{:X}').format(r, g, b)

                warmth = int(((totval - 1000) / 5000) * 100)

                r = 255 // 50 * warmth
                g = 255 - 255 * (warmth - 50) // 50
                if warmth >= 50:
                    r = 255
                if warmth <= 50:
                    g = 255

                color = ""
                color += rgb_to_hex(r, 0, g)
                if len(color) < 6:
                    color += "0"
                if len(color) < 6:
                    color = "0" + color

                fill_cell = PatternFill(patternType='solid', fgColor=color)
                sheet[coor].fill = fill_cell

            else:
                pass

    wb.save(filename=destin)

towrite = scores.copy()
writegraph(towrite)

writeaverage()
