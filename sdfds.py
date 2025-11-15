import random
import shutil
import sys
import time

pause = 0.2
density = 0.10
duckling_width = 5

# Duckling features
LEFT = 'left'
RIGHT = 'right'
BEADY = 'beady'
WIDE = 'wide'
HAPPY = 'happy'
ALOOF = 'aloof'
CHUBBY = 'chubby'
VERY_CHUBBY = 'very chubby'
OPEN = 'open'
CLOSED = 'closed'
OUT = 'out'
DOWN = 'down'
UP = 'up'

HEAD = 'head'
BODY = 'body'
FEET = 'feet'

WIDTH = shutil.get_terminal_size()[0]
WIDTH -= 1  # avoid line wrapping


class Duckling:
    def __init__(self):
        self.direction = random.choice([LEFT, RIGHT])
        self.body = random.choice([CHUBBY, VERY_CHUBBY])
        self.mouth = random.choice([OPEN, CLOSED])
        self.wing = random.choice([OUT, UP, DOWN])

        if self.body == CHUBBY:
            self.eyes = BEADY
        else:
            self.eyes = random.choice([BEADY, WIDE, HAPPY, ALOOF])

        self.partToDisplayNext = HEAD

    def getHeadStr(self):
        headStr = ' '
        if self.direction == LEFT:
            if self.mouth == OPEN:
                headStr += '>'
            elif self.mouth == CLOSED:
                headStr += '='

            if self.eyes == BEADY:
                headStr += '""'
            elif self.eyes == WIDE:
                headStr += "''"
            elif self.eyes == HAPPY:
                headStr += '^^'
            elif self.eyes == ALOOF:
                headStr += '~~'

            headStr += ')'

        elif self.direction == RIGHT:
            headStr += '('

            if self.eyes == BEADY:
                headStr += '""'
            elif self.eyes == WIDE:
                headStr += "''"
            elif self.eyes == HAPPY:
                headStr += '^^'
            elif self.eyes == ALOOF:
                headStr += '~~'

            if self.mouth == OPEN:
                headStr += '<'
            elif self.mouth == CLOSED:
                headStr += '='

        return headStr

    def getBodyStr(self):
        bodyStr = '('
        if self.direction == LEFT:
            if self.body == CHUBBY:
                bodyStr += ' '
            elif self.body == VERY_CHUBBY:
                bodyStr += '  '

            if self.wing == OUT:
                bodyStr += '>'
            elif self.wing == UP:
                bodyStr += '^'
            elif self.wing == DOWN:
                bodyStr += 'v'

            if self.body == CHUBBY:
                bodyStr += ' '
            elif self.body == VERY_CHUBBY:
                bodyStr += '  '

            bodyStr += ')'

        elif self.direction == RIGHT:
            bodyStr += '('
            if self.body == VERY_CHUBBY:
                bodyStr += '  '
            if self.wing == OUT:
                bodyStr += '<'
            elif self.wing == UP:
                bodyStr += '^'
            elif self.wing == DOWN:
                bodyStr += 'v'
            bodyStr += ')'

        return bodyStr

    def getFeetStr(self):
        if self.body == CHUBBY:
            return ' ^^ '
        elif self.body == VERY_CHUBBY:
            return ' ^ ^ '

    def getNextBodyPart(self):
        if self.partToDisplayNext == HEAD:
            self.partToDisplayNext = BODY
            return self.getHeadStr()
        elif self.partToDisplayNext == BODY:
            self.partToDisplayNext = FEET
            return self.getBodyStr()
        elif self.partToDisplayNext == FEET:
            self.partToDisplayNext = None
            return self.getFeetStr()


def main():
    print("Duck Parade starting...")
    time.sleep(1)

    numLanes = WIDTH // duckling_width
    ducklingLanes = [None] * numLanes

    while True:
        for laneNum, ducklingObj in enumerate(ducklingLanes):
            if ducklingObj is None and random.random() <= density:
                ducklingObj = Duckling()
                ducklingLanes[laneNum] = ducklingObj

            if ducklingObj is not None:
                print(ducklingObj.getNextBodyPart(), end='')
                if ducklingObj.partToDisplayNext is None:
                    ducklingLanes[laneNum] = None
            else:
                print(' ' * duckling_width, end='')

        print()
        sys.stdout.flush()
        time.sleep(pause)


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        sys.exit()
