import re

class PasswordStrengthChecker:
    def __init__(self, password):
        self.password = password

    def check_length(self):
        return len(self.password) >= 8

    def check_uppercase(self):
        return re.search(r"[A-Z]", self.password) is not None

    def check_lowercase(self):
        return re.search(r"[a-z]", self.password) is not None

    def check_digits(self):
        return re.search(r"\d", self.password) is not None

    def check_special_chars(self):
        return re.search(r"[^A-Za-z0-9]", self.password) is not None

    def check_password_strength(self):
        return (
            self.check_length()
            and self.check_uppercase()
            and self.check_lowercase()
            and self.check_digits()
            and self.check_special_chars()
        )

def main():
    password = input("Parolni kiriting: ")
    checker = PasswordStrengthChecker(password)
    if checker.check_password_strength():
        print("Parol kuchli!")
    else:
        print("Parol kuchli emas!")

if __name__ == "__main__":
    main()
```

Kodni ishga tushirish uchun quyidagicha qilishingiz mumkin:

1. Kodni qayta yozib, `password` deyarli bo'lsa, `PasswordStrengthChecker` klassi yaratib, `check_password_strength` metodi orqali parolni tekshirib, natija chiqarib ko'ring.
