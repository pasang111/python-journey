import re  # Imports the regular expression module for pattern matching

# A list that stores patient information
medical_records = [
    {  # First patient's information
        'patient_id': 'P1001',  # Stores the unique patient ID
        'age': 34,  # Stores the patient's age
        'gender': 'Female',  # Stores the patient's gender
        'diagnosis': 'Hypertension',  # Stores the patient's diagnosis
        'medications': ['Lisinopril'],  # Stores the patient's medications
        'last_visit_id': 'V2301',  # Stores the patient's last visit ID
    },
    {  # Second patient's information
        'patient_id': 'p1002',  # Stores the unique patient ID
        'age': 47,  # Stores the patient's age
        'gender': 'male',  # Stores the patient's gender
        'diagnosis': 'Type 2 Diabetes',  # Stores the patient's diagnosis
        'medications': ['Metformin', 'Insulin'],  # Stores the patient's medications
        'last_visit_id': 'v2302',  # Stores the patient's last visit ID
    },
    {  # Third patient's information
        'patient_id': 'P1003',  # Stores the unique patient ID
        'age': 29,  # Stores the patient's age
        'gender': 'female',  # Stores the patient's gender
        'diagnosis': 'Asthma',  # Stores the patient's diagnosis
        'medications': ['Albuterol'],  # Stores the patient's medications
        'last_visit_id': 'v2303',  # Stores the patient's last visit ID
    },
    {  # Fourth patient's information
        'patient_id': 'p1004',  # Stores the unique patient ID
        'age': 56,  # Stores the patient's age
        'gender': 'Male',  # Stores the patient's gender
        'diagnosis': 'Chronic Back Pain',  # Stores the patient's diagnosis
        'medications': ['Ibuprofen', 'Physical Therapy'],  # Stores the patient's medications
        'last_visit_id': 'V2304',  # Stores the patient's last visit ID
    }
]


# Checks whether individual patient values are valid
def find_invalid_records(
    patient_id, age, gender, diagnosis, medications, last_visit_id  # Accepts patient information as arguments
):
    constraints = {  # Dictionary containing validation rules for each field
        'patient_id': (  # Validates the patient ID
            isinstance(patient_id, str)  # Checks whether patient ID is a string
            and re.fullmatch(r'p\d+', patient_id, re.IGNORECASE) is not None  # Checks whether ID starts with P/p followed by digits
        ),

        'age': (  # Validates the patient's age
            isinstance(age, int)  # Checks whether age is an integer
            and not isinstance(age, bool)  # Prevents Boolean values from being accepted as integers
            and age >= 18  # Checks whether the patient is at least 18 years old
        ),

        'gender': (  # Validates the patient's gender
            isinstance(gender, str)  # Checks whether gender is a string
            and gender.lower() in ('male', 'female')  # Checks whether gender is male or female, ignoring case
        ),

        'diagnosis': (  # Validates the diagnosis
            isinstance(diagnosis, str) or diagnosis is None  # Accepts a string or None
        ),

        'medications': (  # Validates the medications
            isinstance(medications, list)  # Checks whether medications are stored in a list
            and all(isinstance(item, str) for item in medications)  # Checks whether every medication is a string
        ),

        'last_visit_id': (  # Validates the last visit ID
            isinstance(last_visit_id, str)  # Checks whether visit ID is a string
            and re.fullmatch(r'v\d+', last_visit_id, re.IGNORECASE) is not None  # Checks whether ID starts with V/v followed by digits
        )
    }

    return [  # Returns a list of invalid field names
        key for key, is_valid in constraints.items()  # Iterates through each field and its validation result
        if not is_valid  # Selects fields that fail validation
    ]


# Validates the structure and values of all patient records
def validate(data):

    required_keys = {  # Defines all required dictionary keys
        'patient_id',  # Patient identification field
        'age',  # Patient age field
        'gender',  # Patient gender field
        'diagnosis',  # Patient diagnosis field
        'medications',  # Patient medications field
        'last_visit_id'  # Last visit identification field
    }

    # Check whether the input is a list or tuple
    if not isinstance(data, (list, tuple)):  # Checks whether input is a list or tuple
        print('Invalid format: expected a list or tuple.')  # Displays an error message
        return False  # Stops validation and returns False

    is_invalid = False  # Tracks whether any invalid record is found
    patient_ids = set()  # Creates an empty set to store unique patient IDs

    # Check each patient record
    for index, record in enumerate(data):  # Loops through records with their index positions

        if not isinstance(record, dict):  # Checks whether the current record is a dictionary
            print(f'Invalid format: expected a dictionary at position {index}.')  # Displays an error message
            is_invalid = True  # Marks the data as invalid
            continue  # Skips the current record and moves to the next one

        # Check whether all required keys are present
        if set(record.keys()) != required_keys:  # Compares actual keys with required keys
            print(f'Invalid keys in patient record at position {index}.')  # Displays an invalid keys message
            is_invalid = True  # Marks the data as invalid
            continue  # Skips the current record

        # Check whether patient values are valid
        invalid_fields = find_invalid_records(**record)  # Passes dictionary values as keyword arguments

        for field in invalid_fields:  # Loops through all invalid fields
            print(  # Displays details about the invalid field
                f"Invalid value for '{field}': "  # Displays the field name
                f"'{record[field]}' at position {index}."  # Displays its value and record position
            )
            is_invalid = True  # Marks the data as invalid

        # Check for duplicate patient IDs
        patient_id = record['patient_id']  # Retrieves the current patient's ID

        if isinstance(patient_id, str):  # Checks whether patient ID is a string
            normalized_id = patient_id.upper()  # Converts ID to uppercase for case-insensitive comparison

            if normalized_id in patient_ids:  # Checks whether the ID already exists
                print(  # Displays a duplicate ID error
                    f"Duplicate patient ID '{patient_id}' "  # Displays the duplicate patient ID
                    f"at position {index}."  # Displays its position
                )
                is_invalid = True  # Marks the data as invalid
            else:  # Executes if the patient ID is not already present
                patient_ids.add(normalized_id)  # Adds the normalized ID to the set

    # Display the final validation result
    if is_invalid:  # Checks whether any validation error was found
        print('Validation failed.')  # Displays the failure message
        return False  # Returns False because validation failed

    print('Valid format.')  # Displays the success message
    return True  # Returns True because all records passed validation


# Validate all medical records
validate(medical_records)  # Calls the validate function using the medical records list

# Test the individual record validation function
print(find_invalid_records(**medical_records[0]))  # Validates the first patient record and prints any invalid fields
