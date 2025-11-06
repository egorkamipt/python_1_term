a = ['alpha', 'beta', 'gamma', 'delta', 'epsilon', 'zeta', 'eta', 'theta', 'iota', 'kappa']
s = input()
i = s.find('_')
for j in range(len(a)):
  if a[j] == s[:i]:
    print(j+1, sep = '', end = ' ')
    break
rule_add = {
    'I': 1,
    'V': 5,
    'X': 10,
}
rule_div = {
    ('I', 'V'): 3,
    ('I', 'X'): 8,
}
def roman_to_arabic(roman_number):
    number = 0
    prev_literal = None
    for literal in roman_number:
        if prev_literal and rule_add[prev_literal] < rule_add[literal]:
            number += rule_div[(prev_literal, literal)]
        else:
            number += rule_add[literal]
        prev_literal = literal
    return number
print(roman_to_arabic(s[i+1:]))