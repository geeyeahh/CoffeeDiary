# Lecture 10 slide 11: validate data against defined types and limits.
# Lecture 11 slide 5: separate data-related logic from the interface.
# Return an error string, or an empty string when the entry is valid.
def validate_entry(coffee_name, price, rating, roast_level):
    # Reject a missing or whitespace-only name.
    if coffee_name.strip() == "":
        return "Please enter a coffee name."
    # Lecture 8: exception handling for invalid numeric input.
    try:
        price = float(price)
    except ValueError:
        return "Price must be a number."
    # Reject negative and non-finite prices (existing practice check;
    # exact infinity syntax not verified in lecture materials).
    if not 0 <= price < float('inf'):
        return "Please enter a valid non-negative price."
    # Check the permitted rating and roast ranges.
    if rating not in range(1, 6):
        return "Rating must be between 1 and 5."
    if roast_level not in range(1, 6):
        return "Roast level must be between 1 and 5."
    # No validation errors were found.
    return ""
