def create_character(name, strength, intelligence, charisma):  # Create a character with given stats
    # Validate character name
    if not isinstance(name, str):  # Check if name is a string
        return "The character name should be a string."  # Return error if name is not a string

    if name == "":  # Check if name is empty
        return "The character should have a name."  # Return error if name is empty

    if len(name) > 10:  # Check if name is longer than 10 characters
        return "The character name is too long."  # Return error if name is too long

    if " " in name:  # Check if name contains spaces
        return "The character name should not contain spaces."  # Return error if spaces exist

    # Validate stats
    if not isinstance(strength, int) or not isinstance(intelligence, int) or not isinstance(charisma, int):  # Check if all stats are integers
        return "All stats should be integers."  # Return error if stats are not integers

    if strength < 1 or intelligence < 1 or charisma < 1:  # Check if any stat is below 1
        return "All stats should be no less than 1."  # Return error if any stat is too low

    if strength > 4 or intelligence > 4 or charisma > 4:  # Check if any stat is above 4
        return "All stats should be no more than 4."  # Return error if any stat is too high

    if strength + intelligence + charisma != 7:  # Check if total stats equal 7
        return "The character should start with 7 points."  # Return error if total is not 7

    return (  # Return the character details
        name + "\n" +  # Add character name and move to next line
        "STR " + "●" * strength + "○" * (10 - strength) + "\n" +  # Display strength points
        "INT " + "●" * intelligence + "○" * (10 - intelligence) + "\n" +  # Display intelligence points
        "CHA " + "●" * charisma + "○" * (10 - charisma)  # Display charisma points
    )
