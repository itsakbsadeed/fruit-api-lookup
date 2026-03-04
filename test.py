from fruit import fetch_fruit, extract_fruit_info, print_human_readable, print_machine_readable

# Get user input for fruit name and output format
fruit_name = input("Enter fruit name: ").strip()
output_type = input("Choose output format (human/json): ").strip().lower()

# Fetch fruit data from API
data = fetch_fruit(fruit_name)

if data:
    # Extract only required information
    info = extract_fruit_info(data)

    # Display output based on selected format
    if output_type == "human":
        print_human_readable(info)

    elif output_type == "json":
        print_machine_readable(info)

    else:
        print("Invalid output formtat, please try again!")
