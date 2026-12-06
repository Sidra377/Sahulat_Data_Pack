import pandas as pd

# Clean Customers File
customers = pd.read_csv("customers_messy.csv")
customers = customers.drop_duplicates()
customers.to_csv("customers_clean.csv", index=False)
print("Customers file is cleaned")

# Clean Bookings File
bookings = pd.read_csv("bookings_messy.csv")
bookings = bookings.drop_duplicates()
bookings.to_csv("bookings_clean.csv", index=False)
print("Bookings file is cleaned")

# Clean Payments File
payments = pd.read_csv("payments_messy.csv")
payments = payments.drop_duplicates()
payments.to_csv("payments_clean.csv", index=False)
print("Payments file is cleaned")

print("Done! All 3 files are cleaned")