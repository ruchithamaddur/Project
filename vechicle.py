import mysql.connector
import csv

# ---------------- Database Connection ----------------
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",        # change if needed
        password="pass@word1",    # change if needed
        database="rentaldb", # make sure this DB is created
         use_pure = True
    )

# ---------------- Create Table ----------------
def create_table():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS vehicles (
            vehicle_id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100),
            type VARCHAR(50),
            rent_per_day FLOAT,
            available BOOLEAN DEFAULT TRUE
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS rentals (
            rental_id INT AUTO_INCREMENT PRIMARY KEY,
            vehicle_id INT,
            customer_name VARCHAR(100),
            days INT,
            total_cost FLOAT,
            FOREIGN KEY(vehicle_id) REFERENCES vehicles(vehicle_id)
        )
    """)
    conn.commit()
    conn.close()

# ---------------- Add Vehicle ----------------
def add_vehicle():
    name = input("Enter vehicle name: ")
    vtype = input("Enter vehicle type (Car/Bike/etc): ")
    rent = float(input("Enter rent per day: "))

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO vehicles (name, type, rent_per_day, available) VALUES (%s, %s, %s, %s)",
                   (name, vtype, rent, True))
    conn.commit()
    conn.close()
    print("✅ Vehicle added successfully!")

# ---------------- View Vehicles ----------------
def view_vehicles():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM vehicles")
    rows = cursor.fetchall()
    print("\n--- Vehicle List ---")
    for row in rows:
        print(row)
    conn.close()

# ---------------- Rent a Vehicle ----------------
def rent_vehicle():
    view_vehicles()
    vid = int(input("Enter Vehicle ID to rent: "))
    cname = input("Enter Customer Name: ")
    days = int(input("Enter number of days: "))

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT rent_per_day, available FROM vehicles WHERE vehicle_id=%s", (vid,))
    result = cursor.fetchone()

    if not result:
        print("❌ Vehicle not found!")
        conn.close()
        return

    rent_per_day, available = result
    if not available:
        print("❌ Vehicle is not available!")
        conn.close()
        return

    total_cost = rent_per_day * days
    cursor.execute("INSERT INTO rentals (vehicle_id, customer_name, days, total_cost) VALUES (%s, %s, %s, %s)",
                   (vid, cname, days, total_cost))
    cursor.execute("UPDATE vehicles SET available=%s WHERE vehicle_id=%s", (False, vid))

    conn.commit()
    conn.close()
    print(f"✅ Vehicle rented successfully! Total cost: {total_cost}")

# ---------------- Return Vehicle ----------------
def return_vehicle():
    rid = int(input("Enter Rental ID to return: "))

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT vehicle_id FROM rentals WHERE rental_id=%s", (rid,))
    result = cursor.fetchone()

    if not result:
        print("❌ Rental not found!")
        conn.close()
        return

    vid = result[0]
    cursor.execute("UPDATE vehicles SET available=%s WHERE vehicle_id=%s", (True, vid))
    conn.commit()
    conn.close()
    print("✅ Vehicle returned successfully!")

# ---------------- Export Data ----------------
def export_data():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM rentals")
    rows = cursor.fetchall()

    with open("C:\\Users\\Administrator\\Desktop\\vechproject\\rentals.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Rental ID", "Vehicle ID", "Customer Name", "Days", "Total Cost"])
        writer.writerows(rows)

    conn.close()
    print("✅ Data exported to rentals.csv")

# ---------------- Main Menu ----------------
def main():
    create_table()
    while True:
        print("\n===== Vehicle Rental System =====")
        print("1. Add Vehicle")
        print("2. View Vehicles")
        print("3. Rent Vehicle")
        print("4. Return Vehicle")
        print("5. Export Rentals to CSV")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_vehicle()
        elif choice == "2":
            view_vehicles()
        elif choice == "3":
            rent_vehicle()
        elif choice == "4":
            return_vehicle()
        elif choice == "5":
            export_data()
        elif choice == "6":
            print("🚪 Exiting Vehicle Rental System. Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
