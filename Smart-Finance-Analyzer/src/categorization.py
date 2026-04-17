def categorize(description):
    description = description.lower()

    if "swiggy" in description or "food" in description:
        return "Food"
    elif "uber" in description or "travel" in description:
        return "Travel"
    elif "bill" in description:
        return "Bills"
    else:
        return "Others"
