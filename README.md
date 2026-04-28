# Turing Machine

A simple Turing machine implemented in Python.

# Usage

```
$ python main.py
BUSY BEAVER
Input:
......
Output:
...| 1 | 1 | 1 | 1 | 1 | 1 |...

BINARY COMPLEMENT
Input:
...| 0 | 1 | 0 | 0 | 1 | 1 |...
Output:
...| 1 | 0 | 1 | 1 | 0 | 0 |  |...
```

# Model

## Tape

An infinite extendable data structure divided into cells. Each cell contains a
symbol, unwritten cells contains the blank symbol.

## Head

Operates on the tape, with the ability to:

   * Read a symbol
   * Write a symbol
   * Move left
   * Move right

## State register

Stores the current state of the Turing machine.

## Transition Function

A partial function defined as:
   (current_state, current_symbol) -> (next_state, write_symbol, move_head).

## Machine

The Turing machine consists of:

   * A tape
   * An head
   * A state register
   * A transition function
   * A set of final/accepting states

### Operation

Given the current state and symbol under the head on the tape, call the
transition function and:

   * go to the next state
   * write a symbol on the tape under the head
   * move the head left or right.

When (if) the machine reaches a final/accepting state it halts.
