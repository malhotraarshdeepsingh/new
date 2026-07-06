from security.redactor import Redactor

redactor = Redactor()

fields = {

    "name": "Arshdeep Singh",

    "pan": "ABCDE1234F",

    "aadhaar_number": "123456789012",

    "passport_number": "N1234567",

    "gst_number": "22ABCDE1234F1Z5",

    "account_number": "1234567890123456",

    "ifsc": "SBIN0001234",

    "phone": "9876543210",

    "email": "arshdeep@gmail.com",

}

print(redactor.redact(fields))