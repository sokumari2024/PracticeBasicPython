def is_valid_email(email: str) -> bool:
    if not isinstance(email, str) or email.count("@") != 1:
        return False

    username, domain = email.split("@")
    if not username or len(username) > 20 or not domain:
        return False

    domain_parts = domain.split(".")
    return len(domain_parts) >= 2 and all(domain_parts)


list_of_emails = [
    "brian-23@scaler.com",
    "brute_54@scaler.com",
    "sara@scaler.com",
]
valid_emails = [email for email in list_of_emails if is_valid_email(email)]
#print("Valid emails:")
validlist = []
for email in valid_emails:
    validlist.append(email)
print(validlist)
