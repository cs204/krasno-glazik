import sm

x1 = '''def f(x):  # func
   if x:   # test
     # comment
     return 'foo' '''

x2 = '''#initial comment
def f(x):  # func
   if x:   # test
     # comment
     return 'foo' '''

class CommentsSM(sm.SM):
    startState = 'code'

    def getNextValues(self, state, inp):
        if state == 'code':
            if inp == '#':
                return ('comment', '#')
            else:
                return ('code', None)
        else:
            if inp == '\n':
                return ('code', None)
            else:
                return ('comment', inp)

def runTestsComm():
    m = CommentsSM()

    print( 'Test1:',  [c for c in CommentsSM().transduce(x1) if not c==None])
    print( 'Test2:',  [c for c in CommentsSM().transduce(x2) if not c==None])

    m = CommentsSM()
    m.start()
    [m.getNextValues(m.state, i) for i in ' #foo #bar']
    print( 'Test3:', [c for c in [m.step(i) for i in x2] if not c==None])

runTestsComm()
