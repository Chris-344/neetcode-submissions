class Solution:
    def isValid(self, s: str) -> bool:
        stk=[]

        for ch in s:
            if ch in set(('(','[','{')):
                stk.append(ch)
            elif stk:
                if ((ch =='}' and stk[-1]=='{')
                 or (ch ==')' and stk[-1]=='(') 
                or (ch ==']' and stk[-1]=='[')):
                    stk.pop()
                else:
                    return False
            else:
                return False
        return True if not stk else False