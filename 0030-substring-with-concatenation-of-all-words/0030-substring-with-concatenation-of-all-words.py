from collections import Counter

class Solution(object):
    def findSubstring(self, s, words):
        if not s or not words:
            return []

        word_len = len(words[0])
        word_count = len(words)
        total_len = word_len * word_count
        n = len(s)
        target = Counter(words)
        result = []

        for i in range(word_len):
            left = i
            current_count = Counter()
            words_used = 0

            for j in range(i, n - word_len + 1, word_len):
                word = s[j : j + word_len]

                if word in target:
                    current_count[word] += 1
                    words_used += 1

                    while current_count[word] > target[word]:
                        left_word = s[left : left + word_len]
                        current_count[left_word] -= 1
                        words_used -= 1
                        left += word_len

                    if words_used == word_count:
                        result.append(left)
                else:
                    current_count.clear()
                    words_used = 0
                    left = j + word_len

        return result