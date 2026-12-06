class Hospital:
    def __init__(self):
        self.patients = []

    # Add patient
    def add_patient(self, pid, name, priority):
        if priority not in [1, 2, 3]:
            print("Invalid priority")
            return

        patient = (priority, pid, name)

        self.patients.append(patient)

        # Sort according to priority
        self.patients.sort()

        print("Patient added successfully")

    # Display next patient
    def display_next(self):
        if len(self.patients) == 0:
            print("No patients available")
        else:
            print("Next patient:", self.patients[0])

    # Remove patient after treatment
    def remove_patient(self):
        if len(self.patients) == 0:
            print("No patients available")
        else:
            patient = self.patients.pop(0)
            print("Treated patient:", patient)

    # Display all patients
    def display_all(self):
        if len(self.patients) == 0:
            print("No patients available")
        else:
            print("\nPatient List:")

            for patient in self.patients:
                print(patient)


# Main program

h = Hospital()

while True:

    print("\n----- HOSPITAL MANAGEMENT -----")
    print("1. Add Patient")
    print("2. Display Next Patient")
    print("3. Remove Patient")
    print("4. Display All Patients")
    print("5. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:

            pid = int(input("Enter Patient ID: "))
            name = input("Enter Patient Name: ")
            priority = int(input("Enter Priority (1/2/3): "))

            h.add_patient(pid, name, priority)

        elif choice == 2:
            h.display_next()

        elif choice == 3:
            h.remove_patient()

        elif choice == 4:
            h.display_all()

        elif choice == 5:
            print("Thank you!")
            break

        else:
            print("Invalid choice")

    except ValueError:
        print("Please enter valid input")