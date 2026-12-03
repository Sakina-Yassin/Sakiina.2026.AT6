class UserInputValidator:

    def validate_positive_integers(self, istrings: list[str]) -> list[int]:
        ints: list[int] = []
        for s in istrings:
            try:
                x = int(s)
                if x >= 0:
                    ints.append(x)
            except:
                pass # ignore if not an int
        return ints
    
    def show_validation_message(self, istrings: list[str], vints: list[int]):
        print(f"input: {istrings} contains valid integers: {vints}")