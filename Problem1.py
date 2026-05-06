def max_cyclic_substring_sum(S):
    n = len(S)
    S2 = S + S
    
    char_set = set()
    left = 0
    current_sum = 0
    max_sum = 0
    
    for right in range(2 * n):
        char = S2[right]
        value = ord(char) - ord('a') + 1
        
        while char in char_set or (right - left + 1) > n:
            left_char = S2[left]
            char_set.discard(left_char)   
            current_sum -= (ord(left_char) - ord('a') + 1)
            left += 1
        
        char_set.add(char)
        current_sum += value
        
        max_sum = max(max_sum, current_sum)
    
    return max_sum


S = input().strip()
print(max_cyclic_substring_sum(S))
