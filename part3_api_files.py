import requests
import datetime
import os

response = requests.get("https://dummyjson.com/products")

# --- UTILITY FUNCTIONS ---

def log_error(origin, error_type, message):
    """Writes a timestamped error message to error_log.txt"""
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"[{timestamp}] ERROR in {origin}: {error_type} — {message}\n"
    with open("error_log.txt", "a") as f:
        f.write(log_entry)

def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: Cannot divide by zero"
    except TypeError:
        return "Error: Invalid input types"

# --- TASK 1: FILE OPERATIONS ---
print("## Task 1: Writing Notes")
notes = ["Topic 1: Variables store data.", "Topic 2: Lists are ordered.", "Topic 3: Dicts are key-value."]

with open("python_notes.txt", "w", encoding="utf-8") as f:
    for line in notes:
        f.write(line + "\n")
print("File created successfully.")

# --- TASK 2 & 3: API & ERROR HANDLING ---
print("\n## Task 2: Fetching Products")
try:
    # We use a timeout so the program doesn't hang forever
    response = requests.get("https://dummyjson.com/products?limit=20", timeout=5)
    response.raise_for_status() # Check for HTTP errors
    products = response.json()['products']
    
    print(f"{'ID':<4} | {'Title':<20} | {'Price':<8}")
    print("-" * 35)
    for p in products[:5]: # Showing first 5 for brevity
        print(f"{p['id']:<4} | {p['title'][:20]:<20} | ${p['price']}")

except requests.exceptions.ConnectionError:
    log_error("fetch_products", "ConnectionError", "Internet is down")
    print("Connection failed.")

# --- TASK 4: INPUT LOOP & LOGGING ---
print("\n## Task 4: Interactive Lookup")
while True:
    choice = input("Enter Product ID (1-100) or 'quit': ").strip().lower()
    
    if choice == 'quit':
        break
        
    if not choice.isdigit() or not (1 <= int(choice) <= 100):
        print("Please enter a number between 1 and 100.")
        continue

    # Actual API Call
    res = requests.get(f"https://dummyjson.com/products/{choice}")
    
    if res.status_code == 200:
        data = res.json()
        print(f"Found: {data['title']} - ${data['price']}")
    else:
        print("Product not found.")
        log_error("lookup_product", "HTTPError", f"404 for ID {choice}")

# --- FINAL TRIGGER: FORCE AN ERROR FOR THE LOG ---
print("\nCreating log entries for the final report...")
requests.get("https://dummyjson.com/products/999") # Trigger 404
log_error("manual_trigger", "Testing", "Checking the logger functionality")

print("\n--- ERROR LOG CONTENTS ---")
if os.path.exists("error_log.txt"):
    with open("error_log.txt", "r") as f:
        print(f.read())
