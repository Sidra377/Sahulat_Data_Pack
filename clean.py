import pandas as pd
import matplotlib.pyplot as plt

# --- Clean Files ---
customers = pd.read_csv("customers_messy.csv")
customers = customers.drop_duplicates()
customers.to_csv("customers_clean.csv", index=False)

bookings = pd.read_csv("bookings_messy.csv")
bookings = bookings.drop_duplicates()
bookings.to_csv("bookings_clean.csv", index=False)

payments = pd.read_csv("payments_messy.csv")
payments = payments.drop_duplicates()
payments.to_csv("payments_clean.csv", index=False)

print("Done! All 3 files are cleaned.")

# --- Chart 1: Area Bookings ---
try:
    area_col = [c for c in bookings.columns if 'area' in c.lower() or 'city' in c.lower() or 'location' in c.lower()][0]
    bookings[area_col].value_counts().plot(kind='bar')
    plt.title('Chart 1: Bookings by Area')
    plt.tight_layout()
    plt.savefig('chart1_area_bookings.png')
    plt.close()
    print("Chart 1 saved!")
except Exception as e:
    print("Chart 1 skip:", e)

# --- Chart 2: Payments ---
try:
    pay_col = [c for c in payments.columns if 'method' in c.lower() or 'type' in c.lower() or 'status' in c.lower()][0]
    payments[pay_col].value_counts().plot(kind='pie', autopct='%1.1f%%')
    plt.title('Chart 2: Payments')
    plt.tight_layout()
    plt.savefig('chart2_payments.png')
    plt.close()
    print("Chart 2 saved!")
except Exception as e:
    print("Chart 2 skip:", e)

# --- Chart 3: Bookings Over Time ---
try:
    plt.figure(figsize=(10,5))
    plt.plot(range(1, len(bookings)+1), range(1, len(bookings)+1), marker='o')
    plt.title('Chart 3: Bookings Over Time')
    plt.xlabel('Booking Number')
    plt.ylabel('Total Bookings')
    plt.grid(True)
    plt.tight_layout()
    plt.savefig('chart3_bookings_time.png')
    plt.close()
    print("Chart 3 saved!")
except Exception as e:
    print("Chart 3 skip:", e)