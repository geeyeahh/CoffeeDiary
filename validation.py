from settings import MIN_RATING, MAX_RATING, MIN_ROAST, MAX_ROAST

# basically mainly lec 10 and 11
# Return an error string or an empty string when the entry is valid.
def validate_entry(coffee_name, price, rating, roast_level, cafe_name, origin, notes):
    # Reject a missing or whitespace only name.
    if coffee_name.strip() == "":
        return "Please enter a coffee name."
    # Reject empty or whitespace-only input fields
    if cafe_name.strip() == "":
        return "Please enter where the coffee was purchased."

    if origin.strip() == "":
        return "Please enter the bean origin."

    if notes.strip() == "":
        return "Please enter your tasting notes."
    #what this means is it will check if the price is a num or not and if it is not a num it will return error message
    try:
        price = float(price)
    except ValueError:
        return "Price must be a number."
    # Reject negative and non finite prices (existing practice check;
    # exact infinity syntax not verified in lecture materials).
    if not 0 <= price < float('inf'):
        return "Please enter a valid non-negative price."
    # Check the permitted rating and roast ranges
    if rating not in range(MIN_RATING, MAX_RATING + 1):
        return f"Rating must be between {MIN_RATING} and {MAX_RATING}."
    if roast_level not in range(MIN_ROAST, MAX_ROAST + 1):
        return f"Roast level must be between {MIN_ROAST} and {MAX_ROAST}."
    # No validation errors were found
    return ""
