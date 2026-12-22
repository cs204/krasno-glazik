import sm

print("Часть 1.")

class SumTSM(sm.SM):
    """
    Ввод числа, вывод их сумма, завершает работу,
    когда сумма > 100
    """
    startState = 0

    def getNextValues(self, state, inp):
        newState = state + inp
        return (newState, newState)

    def done(self, state):
        return state > 100

s = SumTSM()
print(s.transduce(range(20)))

print("Часть 2. Повторяет SumTSM 4 раза.")

fourTimes = sm.Repeat(SumTSM(), 4)

print(fourTimes.transduce(range(200)))

print("Часть 3. Считающий автомат.")

class CountUpTo(sm.SM):
    """
    считает от 1 до заданного числа и завершает работу
    """
    startState = 0

    def __init__(self, maxVal):
        self.maxVal = maxVal

    def getNextValues(self, state, inp):
        newState = state + 1
        return (newState, newState)

    def done(self, state):
        return state >= self.maxVal

m = CountUpTo(3)
print(m.run(20))

print("Часть 4. Несколько считающих машин.")

def makeSequenceCounter(nList):
    """nList список чисел возвращает заканчивающийся автомат,
    который считает от 1 до первого числа, затем от 1 до следующего и т.д.
    Он завершается после счтёта до последнего числа.
    """
    return sm.Sequence([CountUpTo(n) for n in nList])

print(makeSequenceCounter([2, 5, 3]).run(20))
