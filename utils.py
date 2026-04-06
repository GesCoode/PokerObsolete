from random import randint


# give dealer cards
def dealercard(dealer, dealed, deck):
    for i in range(5):
        add = givecard(dealed, deck)
        dealer.append(add)


# give player cards
def playercard(pone, dealed, deck):
    for i in range(2):
        add = givecard(dealed, deck)
        pone.append(add)


# append cards to total
def totalcards(total, pone, dealer):
    for x in range(2):
        total.append(pone[x])
    for y in range(5):
        total.append(dealer[y])


# create deck
def createdeck(deck):
    for typ in range(4):
        for cards in range(13):
            deck.append(typ * 100 + cards)


# give a random card
def givecard(dealed, deck):
    createdeck(deck)
    maxi = 51 - len(dealed)
    drawn = randint(0, maxi)
    dealed.append(deck[drawn])
    deck.pop(drawn)
    card = dealed[len(dealed) - 1]
    return card


# find highest card
def highestcard(total, templist, tempwhole, result):
    enum = 0
    for i in range(7):
        tempnum = total[i] % 100
        wholenum = total[i] // 100
        tempwhole.append(wholenum)
        templist.append(tempnum)

    for i in range(2):
        tempnum = total[5 + i] % 100
        if tempnum > enum:
            enum = tempnum

    result.pop(0)
    result.insert(0, enum)


# create frequency list
def frequencylist(reslist, templist):
    for x in range(13):
        num = templist.count(x)
        reslist.append(num)


# find flush
def findflush(tehocop, result, templist):
    acct = 0
    for y in range(4):
        tehocoplist = []
        for x in range(7):
            if tehocop[x] == y:
                tehocoplist.append(templist[x])
                if len(tehocoplist) == 5:
                    for z in range(5):
                        acct += tehocoplist[z]
                    result.pop(5)
                    result.insert(5, acct)
                    for z in range(13):
                        if z not in tehocoplist:
                            pass
                        else:
                            acct = 0
                            for v in range(5):
                                num = z + v
                                if num in tehocoplist:
                                    acct += 1
                                    if acct == 5:
                                        result.pop(7)
                                        result.insert(7, result[5])


# find two pairs, three pairs, four pairs, three matching, four matching, straight and straight flush
def multifind(reslist, result, twomatch, templist, flushlist, total):
    playernum = [total[5] % 100,total[6] % 100]
    for y in range(13):
        num = reslist[y]
        if num == 2 and y in playernum or num == 3 and y in playernum or num == 4 and y in playernum:
            if result[3] != 99 and reslist[y] == total[5] or result[4] < y:  # find if four matches in deck
                result.pop(8)
                result.insert(8, y)

            if result[1] != 99 or result[3] < y:  # find if three matches in deck
                result.pop(3)
                result.insert(3, y)

            if result[1] == 99 or result[1] < y:  # find if two matches in deck
                twomatch.append(y)
                result.pop(1)
                result.insert(1, y)

        if num == 3:  # find three matching cards
            result.pop(2)
            result.insert(2, y)

        if num == 4:  # find four matching cards
            result.pop(6)
            result.insert(6, y)

        if y in templist:  # find straight
            acc = 0
            flushlist.clear()
            for x in range(5):
                if y + x in templist:
                    acc += 1
                    if acc == 5:
                        result.pop(4)
                        result.insert(4, x + y)


# find fullhouse
def findfullhouse(result, twomatch, reslist):
    val4 = []
    val3 = []
    val2 = []
    tempres = []
    enum = 0
    maxim = 0
    maxtemp = 0
    min = 0
    mintemp = 0
    for x in range(13):
        tempres.append(reslist[x])
    for x in range(3):
        if 4 in tempres:
            val4.append(tempres.index(4))
            tempres.pop(val4[len(val4) - 1])
            tempres.insert(val4[len(val4) - 1], 0)

        if 3 in tempres:
            val3.append(tempres.index(3))
            tempres.pop(val3[len(val3) - 1])
            tempres.insert(val3[len(val3) - 1], 0)
        if 2 in tempres:
            val2.append(tempres.index(2))
            tempres.pop(val2[len(val2) - 1])
            tempres.insert(val2[len(val2) - 1], 0)

    if len(val2) > 0:
        enum = 1

    if len(val4) + len(val3) + enum > 1:
        if len(val4) > 0:
            maxim = val4[0]
            val4.pop(0)
        else:
            if len(val3) > 1:
                maxtemp = val3[0]
                if maxtemp < val3[1]:
                    maxim = val3[1]
                    val3.pop(1)
                else:
                    maxim = val3[0]
                    val3.pop(0)
            else:
                maxim = val3[0]
                val3.pop(0)

        if len(val4) + len(val3) < 2 and len(val2) > 0:
            min = val2[0]
            for y in range(len(val2)):
                if min < val2[y]:
                    min = val2[y]
                else:
                    pass
        else:
            if len(val4) > 0:
                min = val4[0]
            else:
                min = val3[0]

            for z in range(len(val3)):
                if len(val3) > 0 and min < val3[z]:
                    min = val3[z]

        result.pop(9)
        result.insert(9, maxim)
        result.pop(10)
        result.insert(10, min)


def printresult(result):
    print(f'highest card = {result[0]}\n'
          f'two matches = {result[1]}\n'
          f'three matches = {result[2]}\n'
          f'twopair, highest = {result[3]}\n'
          f'threepair, highest = {result[8]}\n'
          f'straight, highest = {result[4]}\n'
          f'flush, accumulated = {result[5]}\n'
          f'full house = three cards: {result[9]} two cards: {result[10]}\n'
          f'four matches = {result[6]}\n'
          f'straight flush, accumulated = {result[7]}\n')

# 4 = 4
# 5 = 5
# 6 = 6
# 7 = 7
# 8 = 8
# 9 = 9
# 9 = 10
