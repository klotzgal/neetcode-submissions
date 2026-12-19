class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        l, s1_count, s2_count = 0, [0] * 26, [0] * 26

# ширина окна поиска len(s1)
# сравнение двух массивов

# предзаполнение окна
        for r in range(len(s1)):
            s1_count[ord(s1[r]) - ord('a')] += 1
            s2_count[ord(s2[r]) - ord('a')] += 1
        
# проверка + подсчет совпадений 
        matches = 0
        for i in range(len(s1_count)):
            if s1_count[i] == s2_count[i]:
                matches += 1

        for r in range(len(s1), len(s2)):
            if matches == 26:
                return True

            # расширение окна
            index = ord(s2[r]) - ord('a')
            s2_count[index] += 1

            if s2_count[index] == s1_count[index]:
                matches += 1
                #  если раньше был матч, а теперь сломался
            elif s2_count[index] - 1 == s1_count[index]:
                matches -= 1

            # сужение окна
            index = ord(s2[l]) - ord('a')
            s2_count[index] -= 1
            if s2_count[index] == s1_count[index]:
                matches += 1
            elif s2_count[index] + 1 == s1_count[index]:
                matches -= 1

            l += 1

        return matches == 26




