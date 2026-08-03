while True:
    print("=== STUDENT INCIDENT REPORT MANAGEMENT SYSTEM")
    print(" 1. Submit a new report")
    print(" 2. Review all submitted reports")
    print(" 3. Update report status")
    print(" 4. Count reports by status")
    print(" 5. Exit")
    choice = input(" Enter your choice:").strip()

    if choice == "1":
        print("=== SUBMIT NEW REPORT ===")
        print("Report ID:")
        print(" Enter reporter name:  Aliah")
        input()

    elif choice == "2":
        print("=== REVIEW ALL SUBMITTED REPORTS ===")
        input("Press Enter to go back")

    elif choice == "3":
        print("=== UPDATE REPORT STATUS ===")
        input("Press Enter to go back")

    elif choice == "4":
        print("=== COUNT REPORTS BY STATUS ===")
        input("Press Enter to go back")

    elif choice == "5":
        print("Exiting. Goodbye")
        break