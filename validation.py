# basically mainly lec 10 and 11 
# Return an error string or an empty string when the entry is valid.
def validate_entry(coffee_name, price, rating, roast_level):
    # Reject a missing or whitespace only name.
    if coffee_name.strip() == "":
        return "Please enter a coffee name."
   #what this means is it will check if the price is a num or not and if it is not a num it wil return error message 
    try:
        price = float(price)
    except ValueError:
        return "Price must be a number."
    # Reject negative and non finite prices (existing practice check;
    # exact infinity syntax not verified in lecture materials).
    if not 0 <= price < float('inf'):
        return "Please enter a valid non-negative price."
    # Check the permitted rating and roast ranges
    if rating not in range(1, 6):
        return "Rating must be between 1 and 5."
    if roast_level not in range(1, 6):
        return "Roast level must be between 1 and 5."
    # No validation errors were found
    return ""
