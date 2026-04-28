"""
A simple Turing machine implementation.
"""
import collections as collect


LEFT = -1
RIGHT = 1


class Tape:
    """ The turing machine tape. """
    def __init__(self, blank_symbol, initial_tape=None):
        self._tape = collect.defaultdict(lambda: blank_symbol)
        if initial_tape:
            self._tape.update(enumerate(initial_tape))

    def __getitem__(self, item):
        return self._tape[item]

    def __setitem__(self, key, value):
        self._tape[key] = value

    def __str__(self):
        ordered_tape = [str(symbol) for (_, symbol) in sorted(self._tape.items())]
        return "...| {} |...".format(" | ".join(ordered_tape)) if ordered_tape else "......"


class TuringMachine:
    """ A Turing machine. The transition table shall be on the form:
        (current_state, current_symbol) : (next_state, write_symbol, {LEFT, RIGHT}). """
    def __init__(self, tape, initial_state, final_states, transition_table):
        self._tape = tape
        self._head = 0
        self._state = initial_state
        self._final_states = final_states
        self._transition_table = transition_table

    def __str__(self):
        return str(self._tape)

    def tick(self):
        """ Performs a state transition. """
        if not self.accepted():
            (self._state, self._tape[self._head], move) =\
                self._transition_table[(self._state, self._tape[self._head])]
            self._head += move

    def accepted(self):
        """ Checks if the machine is accepted. """
        return self._state in self._final_states


def run(turing_machine):
    """ Runs a Turing machine. """
    while not turing_machine.accepted():
        turing_machine.tick()
