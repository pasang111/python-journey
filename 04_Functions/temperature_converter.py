
# Function to convert Celsius to Fahrenheit
def convert_temperature(celsius):
    """Convert Celsius temperature to Fahrenheit."""
    return (celsius * 9 / 5) + 32


# Display program title
print("=" * 40)
print("       TEMPERATURE CONVERTER")
print("=" * 40)

# Get temperature input from the user
try:
    celsius = float(input("Enter temperature in Celsius (°C): "))

    # Convert Celsius to Fahrenheit
    fahrenheit = convert_temperature(celsius)

    # Display the result
    print("\nConversion Result")
    print("-" * 40)
    print(f"Celsius:    {celsius:.2f} °C")
    print(f"Fahrenheit: {fahrenheit:.2f} °F")
    print("-" * 40)

except ValueError:
    print("\nError: Please enter a valid numeric temperature.")

print("\nThank you for using the Temperature Converter!")
