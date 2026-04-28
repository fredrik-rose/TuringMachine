"""
Entry point.
"""
from turingmachine import example as ex
from turingmachine import machine as tm


def run(turing_machine, name=""):
    """ Runs a turing machine. """
    print(name)
    print("Input:")
    print(turing_machine)
    tm.run(turing_machine)
    print("Output:")
    print(turing_machine)
    print("")


def main():
    """ Main function. """
    run(ex.busy_beaver(), "BUSY BEAVER")
    run(ex.binary_complement('010011'), "BINARY COMPLEMENT")


if __name__ == "__main__":
    main()
