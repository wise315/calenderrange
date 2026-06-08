import calendar

# 1. Create a reusable function to get and convert the month
def get_month_number(prompt_text):
    """Asks the user for a month and converts it to a number (1-12)."""
    month_input = input(prompt_text).strip()
    
    if month_input.isdigit():
        return int(month_input)
    else:
        formatted_name = month_input.title()
        month_list = list(calendar.month_name)
        if formatted_name in month_list:
            return month_list.index(formatted_name)
            
    # If they typed gibberish, return None
    return None

# 2. Get the year from the user
year = int(input("Enter a year (e.g., 2026): "))

# 3. Use our function twice to get the start and end months!
start_month = get_month_number("Enter the start month (number or name, e.g., 3 or March): ")
end_month = get_month_number("Enter the end month (number or name, e.g., 8 or August): ")

# 4. Validate the inputs and print the calendars
if start_month is not None and end_month is not None:
    
    # Safety Check: What if they enter August as the start and March as the end?
    # This swaps them so the program doesn't break!
    if start_month > end_month:
        start_month, end_month = end_month, start_month

    print(f"\n--- Calendar Range for {year} ---")
    
    # Loop from the start month to the end month (inclusive)
    for current_month in range(start_month, end_month + 1):
        print(calendar.month(year, current_month))
        
else:
    print("Error: One of the months entered was invalid. Please try again.")