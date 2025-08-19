import re

# Input and output file paths
input_file = 'input.txt'
output_file = 'extracted_emails.txt'

# Regex pattern for email addresses
email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'

# Read the input file
with open(input_file, 'r') as file:
    content = file.read()

# Find all email addresses using regex
emails = re.findall(email_pattern, content)

# Remove duplicates and sort them (optional)
unique_emails = sorted(set(emails))

# Write extracted emails to output file
with open(output_file, 'w') as file:
    for email in unique_emails:
        file.write(email + '\n')

print(f"{len(unique_emails)} unique email(s) extracted and saved to '{output_file}'")
