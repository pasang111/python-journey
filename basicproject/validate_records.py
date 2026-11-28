
import re

# A list that stores patient information
medical_records = [
    {
        'patient_id': 'P1001',
        'age': 34,
        'gender': 'Female',
        'diagnosis': 'Hypertension',
        'medications': ['Lisinopril'],
        'last_visit_id': 'V2301',
    },
    {
        'patient_id': 'p1002',
        'age': 47,
        'gender': 'male',
        'diagnosis': 'Type 2 Diabetes',
        'medications': ['Metformin', 'Insulin'],
        'last_visit_id': 'v2302',
    },
    {
        'patient_id': 'P1003',
        'age': 29,
        'gender': 'female',
        'diagnosis': 'Asthma',
        'medications': ['Albuterol'],
        'last_visit_id': 'v2303',
    },
    {
        'patient_id': 'p1004',
        'age': 56,
        'gender': 'Male',
        'diagnosis': 'Chronic Back Pain',
        'medications': ['Ibuprofen', 'Physical Therapy'],
        'last_visit_id': 'V2304',
    }
]


# Checks whether individual patient values are valid
def find_invalid_records(
    patient_id, age, gender, diagnosis, medications, last_visit_id
):
    constraints = {
        'patient_id': (
            isinstance(patient_id, str)
            and re.fullmatch(r'p\d+', patient_id, re.IGNORECASE) is not None
        ),

        'age': (
            isinstance(age, int)
            and not isinstance(age, bool)
            and age >= 18
        ),

        'gender': (
            isinstance(gender, str)
            and gender.lower() in ('male', 'female')
        ),

        'diagnosis': (
            isinstance(diagnosis, str) or diagnosis is None
        ),

        'medications': (
            isinstance(medications, list)
            and all(isinstance(item, str) for item in medications)
        ),

        'last_visit_id': (
            isinstance(last_visit_id, str)
            and re.fullmatch(r'v\d+', last_visit_id, re.IGNORECASE) is not None
        )
    }

    return [
        key for key, is_valid in constraints.items()
        if not is_valid
    ]


# Validates the structure and values of all patient records
def validate(data):

    required_keys = {
        'patient_id',
        'age',
        'gender',
        'diagnosis',
        'medications',
        'last_visit_id'
    }

    # Check whether the input is a list or tuple
    if not isinstance(data, (list, tuple)):
        print('Invalid format: expected a list or tuple.')
        return False

    is_invalid = False
    patient_ids = set()

    # Check each patient record
    for index, record in enumerate(data):

        if not isinstance(record, dict):
            print(f'Invalid format: expected a dictionary at position {index}.')
            is_invalid = True
            continue

        # Check whether all required keys are present
        if set(record.keys()) != required_keys:
            print(f'Invalid keys in patient record at position {index}.')
            is_invalid = True
            continue

        # Check whether patient values are valid
        invalid_fields = find_invalid_records(**record)

        for field in invalid_fields:
            print(
                f"Invalid value for '{field}': "
                f"'{record[field]}' at position {index}."
            )
            is_invalid = True

        # Check for duplicate patient IDs
        patient_id = record['patient_id']

        if isinstance(patient_id, str):
            normalized_id = patient_id.upper()

            if normalized_id in patient_ids:
                print(
                    f"Duplicate patient ID '{patient_id}' "
                    f"at position {index}."
                )
                is_invalid = True
            else:
                patient_ids.add(normalized_id)

    # Display the final validation result
    if is_invalid:
        print('Validation failed.')
        return False

    print('Valid format.')
    return True


# Validate all medical records
validate(medical_records)

# Test the individual record validation function
print(find_invalid_records(**medical_records[0]))
