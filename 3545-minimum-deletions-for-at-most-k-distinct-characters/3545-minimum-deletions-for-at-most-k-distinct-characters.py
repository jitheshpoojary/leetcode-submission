from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = Counter(s)

        counts = sorted(freq.values())

        deletions = 0
        distinct = len(counts)

        for count in counts:
            if distinct <= k:
                break

            deletions += count
            distinct -= 1

        return deletions