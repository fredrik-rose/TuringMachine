"""
Turing machine example programs.
"""
from turingmachine import machine as tm


def busy_beaver():
    """ Busy beaver turing machine implementation. """
    blank_symbol = 0
    initial_state = 'A'
    final_states = ('F',)
    transition_function = {
        ('A', 0): ('B', 1, tm.RIGHT),
        ('A', 1): ('F', 1, tm.RIGHT),
        ('B', 0): ('C', 0, tm.RIGHT),
        ('B', 1): ('B', 1, tm.RIGHT),
        ('C', 0): ('C', 1, tm.LEFT),
        ('C', 1): ('A', 1, tm.LEFT)
    }
    tape = tm.Tape(blank_symbol)
    return tm.TuringMachine(tape, initial_state, final_states, transition_function)


def binary_complement(binary_string):
    """ Binary complement turing machine implementation. """
    blank_symbol = ''
    initial_state = 'A'
    final_states = ('F',)
    transition_function = {
        ('A', '0'): ('A', 1, tm.RIGHT),
        ('A', '1'): ('A', 0, tm.RIGHT),
        ('A', ''): ('F', '', tm.RIGHT)
    }
    tape = tm.Tape(blank_symbol, binary_string)
    return tm.TuringMachine(tape, initial_state, final_states, transition_function)
