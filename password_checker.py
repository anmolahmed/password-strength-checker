import re

def check_password_strength(password):

    score = 0

    if len(password) >= 8:
        score += 1

    if re.search("[a-z]", password):
        score += 1

    if re.search("[A-Z]", password):
        score += 1

    if re.search("[0-9]", password):
        score += 1

    if re.search("[!@#$%^&*()]", password):
        score += 1

    return score


def classify_password(score):

    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Medium"
    else:
        return "Strong"

# SECURITY FEATURES:
def security_checks(password):
	# CASE_1: empty password or just spaces
	if not password or password.strip() == "":
		return "[!] INVALID PASSWORD: Password field cannot be empty."

	# CASE_2: very long password
	if len(password) > 100:
		return "[!] INVALID PASSWORD: Password exceeds maximum limit (100 chars)."

	# CASE_3: dictionary password detection (Checking common simple passwords)
	dictionary = ["password", "123456", "admin", "welcome", "qwerty"]
	if password.lower() in dictionary:
		return "[!] SECURITY ALERT: Common dictionary word detected."

	# CASE_4: repeated character detection (When same character appears 3 times in a row)
	for i in range(len(password) - 2):
		if password[i] == password[i+1] == password[i+2]:
			return "[!] SECURITY ALERT: Excessive character repetition detected."

	# CASE_5: sequential pattern detection (Checking if characters follow each other in alphabetical/number order)
	for i in range(len(password) - 2):
		if ord(password[i]) + 1 == ord(password[i+1]) and ord(password[i+1]) + 1 == ord(password[i+2]):
			return "[!] SECURITY ALERT: Sequential character pattern detected."
	return None

def main():

	print ("\n" + "=" * 45)
	print ("    PASSWORD STRENGTH CHECKER    ")
	print ("=" * 45)
	print ("Type 'exit' to close the program.")

	while True:

		password = input("\nEnter a password: ")

		if password.lower() == 'exit':
			print ("Exiting System... DONE.")
			break


		# CHECK FOR CRITICAL SECURITY FLAWS AND EDGE CASES
		error = security_checks(password)

		if error:
			print ("-" * 45)
			print (error)
			print ("Final Result: INSECURE")
			print ("-" * 45)
			continue

		else:
			score = check_password_strength(password)
			result = classify_password(score)

			print ("-" * 45)
			print("Password Strength:", result)
			print ("-" * 45)


			# FEEDBACK FOR IMPROVEMENT
			if result != "Strong":
				print ("\nSECURITY RECOMMENDATIONS:")

				printed = False

				if len(password) < 12:
					print (" -> Increase length to 12+ characters for better security.")
					printed = True

				if not re.search("[!@#$%^&*()]", password):
					print (" -> Include special characters for better security.")
					printed = True

				if not re.search("[0-9]", password):
					print (" -> Add numbers for better security.")
					printed = True

				if not printed:
					print (" -> No additional recommendations. Password is fairly strong.")

			# if password is Strong, either exit or try another
			if result == "Strong":
				print ("\n[SUCCESS] This password meets all security standards.")

if __name__ == "__main__":
    main()
