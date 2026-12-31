# Ahmed Salama | Python Fundamentals & Applied Projects
"""Repeated questions with validation, and a counter without global state."""


def ask(prompt, convert=str, attempts=3, read=input):
    """Ask until convert accepts the answer.

    Type cancel to stop. After the last attempt the error is raised again.
    """
    tries = 0
    while True:
        text = read(prompt).strip()
        if text.lower() == "cancel":
            raise ValueError("Cancelled")
        try:
            return convert(text)
        except ValueError as error:
            tries += 1
            if tries >= attempts:
                raise
            print(f"{error}. Try again or type cancel.")


def counter():
    """Return a function that counts its own calls in an enclosing scope."""
    count = 0

    def add(step=1):
        nonlocal count
        count += step
        return count

    return add
