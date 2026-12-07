import re

text = (
    "<b>Order #5375</b> | Contact: example@gmail.com or +91 99999 99999. "
    "Thanks! https://example.com/orders"
)
order_pattern = r"\bOrder\s+#(\d+)\b"
email_pattern = r"\b[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}\b"
phone_pattern = r"(?:\+91\s*)?[6-9]\d{4}\s?\d{5}\b"

print("Original:", text)
print("Order numbers:", re.findall(order_pattern, text))
print("Emails:", re.findall(email_pattern, text))
print("Phones:", re.findall(phone_pattern, text))

cleaned = re.sub(r"<[^>]+>|https?://\S+", "", text)
cleaned = re.sub(email_pattern, "[EMAIL]", cleaned)
cleaned = re.sub(phone_pattern, "[PHONE]", cleaned)
print("Cleaned:", re.sub(r"\s+", " ", cleaned).strip())
