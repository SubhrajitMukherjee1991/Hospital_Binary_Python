import pickle

FILE_NAME = 'hospital.dat'


# -----------------------------
# Add Patient Record
# -----------------------------
def addPatient():
    pid = int(input('Enter Patient ID: '))
    name = input('Enter Patient Name: ')
    age = int(input('Enter Age: '))
    disease = input('Enter Disease: ')
    doctor = input('Enter Doctor Name: ')

    rec = {
        'PatientID': pid,
        'Name': name,
        'Age': age,
        'Disease': disease,
        'Doctor': doctor
    }

    with open(FILE_NAME, 'ab') as f:
        pickle.dump(rec, f)

    print('Patient Record Added Successfully')


# -----------------------------
# Display All Patients
# -----------------------------
def displayPatients():

    try:
        with open(FILE_NAME, 'rb') as f:

            print('\n--- Patient Records ---\n')

            while True:
                try:
                    rec = pickle.load(f)

                    print('Patient ID :', rec['PatientID'])
                    print('Name       :', rec['Name'])
                    print('Age        :', rec['Age'])
                    print('Disease    :', rec['Disease'])
                    print('Doctor     :', rec['Doctor'])
                    print('-' * 30)

                except EOFError:
                    break

    except FileNotFoundError:
        print('No records found')


# -----------------------------
# Search Patient by ID
# -----------------------------
def searchPatient(pid):

    flag = False

    try:
        with open(FILE_NAME, 'rb') as f:

            while True:
                try:
                    rec = pickle.load(f)

                    if rec['PatientID'] == pid:
                        print('\nPatient Found\n')
                        print('Patient ID :', rec['PatientID'])
                        print('Name       :', rec['Name'])
                        print('Age        :', rec['Age'])
                        print('Disease    :', rec['Disease'])
                        print('Doctor     :', rec['Doctor'])
                        flag = True

                except EOFError:
                    break

        if not flag:
            print('Patient Record Not Found')

    except FileNotFoundError:
        print('File does not exist')


# -----------------------------
# Update Disease
# -----------------------------
def updateDisease(pid, newDisease):

    reclst = []
    found = False

    try:
        with open(FILE_NAME, 'rb') as f:

            while True:
                try:
                    rec = pickle.load(f)

                    if rec['PatientID'] == pid:
                        rec['Disease'] = newDisease
                        found = True

                    reclst.append(rec)

                except EOFError:
                    break

        with open(FILE_NAME, 'wb') as f:
            for x in reclst:
                pickle.dump(x, f)

        if found:
            print('Disease Updated Successfully')
        else:
            print('Patient Record Not Found')

    except FileNotFoundError:
        print('File does not exist')


# -----------------------------
# Delete Patient Record
# -----------------------------
def deletePatient(pid):

    reclst = []
    found = False

    try:
        with open(FILE_NAME, 'rb') as f:

            while True:
                try:
                    rec = pickle.load(f)

                    if rec['PatientID'] == pid:
                        found = True
                        continue

                    reclst.append(rec)

                except EOFError:
                    break

        with open(FILE_NAME, 'wb') as f:
            for x in reclst:
                pickle.dump(x, f)

        if found:
            print('Patient Record Deleted Successfully')
        else:
            print('Patient Record Not Found')

    except FileNotFoundError:
        print('File does not exist')


# -----------------------------
# Count Total Patients
# -----------------------------
def totalPatients():

    count = 0

    try:
        with open(FILE_NAME, 'rb') as f:

            while True:
                try:
                    pickle.load(f)
                    count += 1

                except EOFError:
                    break

        print('Total Patients =', count)

    except FileNotFoundError:
        print('No records found')


# -----------------------------
# Search Patient by Doctor Name
# -----------------------------
def searchByDoctor(dname):

    found = False

    try:
        with open(FILE_NAME, 'rb') as f:

            while True:
                try:
                    rec = pickle.load(f)

                    if rec['Doctor'].lower() == dname.lower():
                        print('Patient ID :', rec['PatientID'])
                        print('Name       :', rec['Name'])
                        print('Age        :', rec['Age'])
                        print('Disease    :', rec['Disease'])
                        print('Doctor     :', rec['Doctor'])
                        print('-' * 30)
                        found = True

                except EOFError:
                    break

        if not found:
            print('No Patient Found Under This Doctor')

    except FileNotFoundError:
        print('File does not exist')


# -----------------------------
# Display Senior Citizens
# -----------------------------
def seniorCitizens():

    found = False
    count = 0

    try:
        with open(FILE_NAME, 'rb') as f:

            while True:
                try:
                    rec = pickle.load(f)

                    if rec['Age'] >= 60:
                        count += 1
                        
                        print('Senior Citizen Patient #', count)
                        print('Patient ID :', rec['PatientID'])
                        print('Name       :', rec['Name'])
                        print('Age        :', rec['Age'])
                        print('Disease    :', rec['Disease'])
                        print('Doctor     :', rec['Doctor'])
                        print('-' * 30)
                        found = True
            

                except EOFError:
                    break

        if not found:
            print('No Senior Citizen Patients Found')

    except FileNotFoundError:
        print('File does not exist')


# -----------------------------
# Count Patients by Disease
# -----------------------------
def countDisease(disease):

    count = 0

    try:
        with open(FILE_NAME, 'rb') as f:

            while True:
                try:
                    rec = pickle.load(f)

                    if rec['Disease'].lower() == disease.lower():
                        count += 1

                except EOFError:
                    break

        print('Total Patients Having', disease, '=', count)

    except FileNotFoundError:
        print('File does not exist')


# -----------------------------
# Update Doctor Name
# -----------------------------
def updateDoctor(pid, newDoctor):

    reclst = []
    found = False

    try:
        with open(FILE_NAME, 'rb') as f:

            while True:
                try:
                    rec = pickle.load(f)

                    if rec['PatientID'] == pid:
                        rec['Doctor'] = newDoctor
                        found = True

                    reclst.append(rec)

                except EOFError:
                    break

        with open(FILE_NAME, 'wb') as f:
            for x in reclst:
                pickle.dump(x, f)

        if found:
            print('Doctor Updated Successfully')
        else:
            print('Patient Record Not Found')

    except FileNotFoundError:
        print('File does not exist')


# -----------------------------
# Display Patients in Alphabetical Order
# -----------------------------
def displaySortedPatients():

    reclst = []

    try:
        with open(FILE_NAME, 'rb') as f:

            while True:
                try:
                    rec = pickle.load(f)
                    reclst.append(rec)

                except EOFError:
                    break

        reclst.sort(key=lambda x: x['Name'])

        print('--- Patients Sorted By Name ---')

        for rec in reclst:
            print('Patient ID :', rec['PatientID'])
            print('Name       :', rec['Name'])
            print('Age        :', rec['Age'])
            print('Disease    :', rec['Disease'])
            print('Doctor     :', rec['Doctor'])
            print('-' * 30)

    except FileNotFoundError:
        print('No records found')


# -----------------------------
# Delete All Records
# -----------------------------
def deleteAllRecords():

    with open(FILE_NAME, 'wb') as f:
        pass

    print('All Patient Records Deleted Successfully')


# -----------------------------
# Main Menu
# -----------------------------
while True:

    print('\n===== Hospital Management System =====')
    print('1. Add Patient Record')
    print('2. Display All Records')
    print('3. Search Patient')
    print('4. Update Disease')
    print('5. Delete Patient Record')
    print('6. Total Patients')
    print('7. Search By Doctor')
    print('8. Display Senior Citizens')
    print('9. Count Patients By Disease')
    print('10. Update Doctor Name')
    print('11. Display Patients Sorted By Name')
    print('12. Delete All Records')
    print('13. Exit')

    choice = int(input('Enter your choice: '))

    if choice == 1:
        addPatient()

    elif choice == 2:
        displayPatients()

    elif choice == 3:
        pid = int(input('Enter Patient ID to search: '))
        searchPatient(pid)

    elif choice == 4:
        pid = int(input('Enter Patient ID: '))
        disease = input('Enter New Disease: ')
        updateDisease(pid, disease)

    elif choice == 5:
        pid = int(input('Enter Patient ID to delete: '))
        deletePatient(pid)

    elif choice == 6:
        totalPatients()

    elif choice == 7:
        dname = input('Enter Doctor Name: ')
        searchByDoctor(dname)

    elif choice == 8:
        seniorCitizens()

    elif choice == 9:
        disease = input('Enter Disease Name: ')
        countDisease(disease)

    elif choice == 10:
        pid = int(input('Enter Patient ID: '))
        doctor = input('Enter New Doctor Name: ')
        updateDoctor(pid, doctor)

    elif choice == 11:
        displaySortedPatients()

    elif choice == 12:
        deleteAllRecords()

    elif choice == 13:
        print('Program Ended')
        break

    else:
        print('Invalid Choice')
