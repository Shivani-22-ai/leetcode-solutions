class Solution:
    def countMatches(self, items: list[list[str]], ruleKey: str, ruleValue: str) -> int:
        if ruleKey == "type":
            f = 0
        elif ruleKey == "color":
            f = 1
        else:
            f = 2
        c = 0
        for i in items:
            if i[f] == ruleValue:
                c+=1
        return c