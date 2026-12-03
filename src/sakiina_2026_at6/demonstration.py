from validator import UserInputValidator

v1 = UserInputValidator()
v2 = UserInputValidator()

input = ["1", "2", "3", "A", "SAKYAS", "3.14", "-9", "6", "-8", "0"]


v1.show_validation_message(input, v1.validate_positive_integers(input))
v2.show_validation_message(input, v2.validate_positive_integers(input))

