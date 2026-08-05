# Password Strength Checker

Developed as part of my Secure Software Design and Development coursework at the University of Sharjah.

## Project Description
This project implements a password strength checker in Python. The program evaluates a user-entered password, flags common security weaknesses, and gives a strength rating along with recommendations for improvement.

It follows basic secure software design principles by validating input and identifying common weak password patterns before scoring the password.

## How the Program Works

1. The user enters a password.
2. The program first checks for critical security issues (edge cases like empty input or known weak patterns).
3. If a critical issue is found, the password is immediately marked as insecure.
4. Otherwise, the password is scored based on strength rules.
5. The score is classified as Weak, Medium, or Strong.
6. If the password isn't Strong, the program provides specific recommendations to improve it.

## Security Features Implemented

**1. Length Check**
- Password must be at least 8 characters.

**2. Character Variety Check**

The password is checked for:
- Lowercase letters
- Uppercase letters
- Numbers
- Special characters

**3. Dictionary Attack Detection**
- Flags common passwords such as "password", "123456", "admin", "welcome", "qwerty".

**4. Repeated Character Detection**
- Detects patterns like "aaa" or "111" (same character three times in a row).

**5. Sequential Pattern Detection**
- Detects patterns like "abc" or "123" (consecutive ascending characters).

**6. Input Validation (Edge Cases)**
- Empty password or spaces only
- Passwords over 100 characters

**7. Security Recommendations**

For any password that isn't rated Strong, the program suggests:
- Increasing length to at least 12 characters
- Adding special characters
- Adding numbers

## Password Strength Classification

| Score | Strength |
|-------|----------|
| 0-2   | Weak     |
| 3-4   | Medium   |
| 5     | Strong   |

## Example Test Cases

**Test Case 1 — Empty Password**

Input: `[Enter]`

Output:
```
INVALID PASSWORD: Password field cannot be empty.
Final Result: INSECURE
```

**Test Case 2 — Common Password**

Input: `password`

Output:
```
[!] SECURITY ALERT: Common dictionary word detected.
Final Result: INSECURE
```

**Test Case 3 — Weak Password**

Input: `abc123`

Output:
```
[!] SECURITY ALERT: Sequential character pattern detected.
Final Result: INSECURE
```

**Test Case 4 — Medium Password**

Input: `Password124`

Output:
```
Password Strength: Medium
SECURITY RECOMMENDATIONS:
 -> Increase length to 12+ characters for better security.
 -> Include special characters for better security.
```

**Test Case 5 — Very Long Password**

Input: `[100+ character password]`

Output:
```
INVALID PASSWORD: Password exceeds maximum limit (100 chars)
Final Result: INSECURE
```

**Test Case 6 — Strong Password**

Input: `P@ssw0rd2025`

Output:
```
Password Strength: Strong
[SUCCESS] This password meets all security standards.
```

## How to Run the Program

1. Install Python 3
2. Open a terminal
3. Run:
```
python password_checker.py
```
4. Enter a password when prompted

## Possible Future Improvements
- Integrate the Have I Been Pwned API to check if a password has appeared in a known data breach
- Add a graphical interface instead of command-line input
- Expand the dictionary list with a larger common-password dataset

## Conclusion
This project demonstrates basic secure coding practices by identifying weak passwords and preventing insecure input before it's accepted. It shows how a few simple validation checks can meaningfully improve password security.
