"""Computes S(x) = sum_{n=0}^inf (-1)^n x^n / (n! (n+1)!) for x in [A; B].

The user enters x and the desired accuracy eps. The series is summed until
the first term with |a_n(x)| < eps is reached (that term is included).
Terms are obtained from the recurrence a_n = a_{n-1} * (-x) / (n (n + 1)),
a_0 = 1.
"""

A = 0.0
B = 1.0


class _OutOfRangeError(Exception):
    """Raised when a number is syntactically valid but not acceptable."""


def s(x, eps):
    """Return the partial sum S_k(x) with the first |a_k(x)| < eps."""
    term = 1.0
    total = term
    n = 0
    while term >= eps or term <= -eps:
        n += 1
        term *= -x / (n * (n + 1))
        total += term
    return total


def _main():
    """Run the dialogue with the user and print the results."""
    print("Author: Patlaichuk Viktoriia, group K-11")
    print("Variant 29: compute sum of the series "
          "on [0; 1] at a given x with a given accuracy")
    try:
        x = float(input(f"Enter x from [{A}; {B}]: "))
        if not A <= x <= B:
            raise _OutOfRangeError(f"x must belong to [{A}; {B}]")
        eps = float(input("Enter accuracy eps (a number greater than 0): "))
        if not eps > 0:
            raise _OutOfRangeError("eps must be greater than 0")
        print("***** do calculations ...", end=" ", flush=True)
        result = s(x, eps)
        print("done")
        print(f"for x = {x:.8f}")
        print(f"for eps = {eps:.7E}")
        print(f"result = {result:.9f}")
    except KeyboardInterrupt:
        print("program aborted")
    except EOFError:
        print("***** error")
        print("Input ended unexpectedly, cannot read the value")
    except ValueError:
        print("***** error")
        print("The entered text is not a real number, cannot calculate")
    except _OutOfRangeError as err:
        print("***** error")
        print(f"Incorrect value: {err}. Cannot calculate")


_main()