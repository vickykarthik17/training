print(0.1 + 0.2)
print(round(2.675, 2))
print(0.1 * 3 == 0.3)
'''
Output : 
0.30000000000000004
2.67
False

Reason:
Python uses binary floating-point representation (float). Many decimal fractions cannot be represented exactly in binary.

For example:
- 0.1 is stored as an approximation.
- 0.2 is also stored as an approximation.
- Adding them produces a tiny precision difference.
- round(2.675, 2) rounds the actual stored binary value, not an exact decimal 2.675.
'''


