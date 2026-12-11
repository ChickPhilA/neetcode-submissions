class Solution:
    def countSeniors(self, details: List[str]) -> int:
        seniors = 0
        for citizen in details:
            age = int(citizen[11:13])
            if age > 60:
                seniors += 1

        return seniors
