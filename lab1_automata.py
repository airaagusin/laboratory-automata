# Automata Theory and Formal Languages - Laboratory 1

# ----------------------
# AUTOMATON 1
# ----------------------
# States: a (start), b, 0, 1 (final)
# Transitions: a --0,1--> a; a --b--> b; b --0--> 0; 0 --1--> 1 (final)

def automaton1(input_string):
    state = 'a'  # start state
    for char in input_string:
        if state == 'a':
            if char in ['0', '1']:
                state = 'a'
            elif char == 'b':
                state = 'b'
            else:
                return False
        elif state == 'b':
            if char == '0':
                state = '0'
            else:
                return False
        elif state == '0':
            if char == '1':
                state = '1'
            else:
                return False
        elif state == '1':
            return False
    return state == '1'

accepted_1 = ['b01', '0b01', '11b01']  # Examples of accepted
rejected_1 = ['b0', '01b1', 'bb01']    # Examples of rejected

# ----------------------
# AUTOMATON 2
# ----------------------
# States: q0 (start), q1, q2, q3 (final)
# Transitions:
# q0 -a-> q1
# q0 -b-> q2
# q1 -b-> q3
# q2 -a-> q3
# q1 -a-> q0
# q2 -b-> q0
# q3 -a-> q2
# q3 -b-> q1

def automaton2(input_string):
    state = 'q0'  # start
    for char in input_string:
        if state == 'q0':
            if char == 'a':
                state = 'q1'
            elif char == 'b':
                state = 'q2'
            else:
                return False
        elif state == 'q1':
            if char == 'a':
                state = 'q0'
            elif char == 'b':
                state = 'q3'
            else:
                return False
        elif state == 'q2':
            if char == 'a':
                state = 'q3'
            elif char == 'b':
                state = 'q0'
            else:
                return False
        elif state == 'q3':
            if char == 'a':
                state = 'q2'
            elif char == 'b':
                state = 'q1'
            else:
                return False
    return state == 'q3'

accepted_2 = ['ab', 'ba', 'aab']   # Examples of accepted
rejected_2 = ['aa', 'bb', 'aba']   # Examples of rejected

# ----------------------
# TEST RESULTS
# ----------------------

print("Automaton 1:")
for s in accepted_1:
    print(f"{s}: {'ACCEPTED' if automaton1(s) else 'REJECTED'}")
for s in rejected_1:
    print(f"{s}: {'ACCEPTED' if automaton1(s) else 'REJECTED'}")

print("\nAutomaton 2:")
for s in accepted_2:
    print(f"{s}: {'ACCEPTED' if automaton2(s) else 'REJECTED'}")
for s in rejected_2:
    print(f"{s}: {'ACCEPTED' if automaton2(s) else 'REJECTED'}")
