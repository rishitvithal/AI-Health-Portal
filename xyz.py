def solution(letters):
    first_lower = {}
    first_upper = {}
    last_lower = {}
    first_occurrence = {}
    
    for i, char in enumerate(letters):
        lower_char = char.lower()
        if char.islower():
            if lower_char not in first_lower:
                first_lower[lower_char] = i
                first_occurrence[lower_char] = i
            last_lower[lower_char] = i
        else:
            if lower_char not in first_upper:
                first_upper[lower_char] = i
            if lower_char not in first_occurrence:
                first_occurrence[lower_char] = i
    
    count = 0
    for char in set(letters.lower()):
        if char in first_lower and char in first_upper:
            if last_lower[char] < first_upper[char]:
                count += 1
                
    return count

def run_tests():
    test_cases = [
        ("aaAbcCABBc", 2),
        ("xyzXYZabcABC", 6),
        ("ABCabcAefG", 0),
        ("aA", 1),
        ("Aa", 0),
        ("abcABC", 3),
        ("ABCabc", 0),
        ("aabbccABCDEF", 3),
        ("", 0),
        ("abcdef", 0),
        ("ABCDEF", 0)
    ]
    
    for i, (test_input, expected) in enumerate(test_cases, 1):
        result = solution(test_input)
        assert result == expected, f"Test case {i} failed: input='{test_input}', expected={expected}, got={result}"
        print(f"Test case {i} passed: input='{test_input}', result={result}")

if __name__ == "__main__":
    run_tests()