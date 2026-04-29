import pickle
import os

# ---------------- PATIENT ----------------

def addPatient():
    file = open('patient.bin','ab')
    pid = input("\n Enter Patient ID : ")
    name = input(" Enter Patient Name : ")
    age = input(" Enter Age : ")
    disease = input(" Enter Disease : ")
    mobile = input(" Enter Mobile : ")

    pickle.dump(pid,file)
    pickle.dump(name,file)
    pickle.dump(age,file)
    pickle.dump(disease,file)
    pickle.dump(mobile,file)

    file.close()
    print(" Patient Added Successfully!")

def viewPatients():
    try:
        file = open('patient.bin','rb')
        while True:
            print("\n ID :",pickle.load(file))
            print(" Name :",pickle.load(file))
            print(" Age :",pickle.load(file))
            print(" Disease :",pickle.load(file))
            print(" Mobile :",pickle.load(file))
            print("----------------------------")
    except:
        print("\n All Patients Displayed!")
        file.close()

def deletePatient():
    file1 = open('patient.bin','rb')
    file2 = open('temp.bin','ab')

    pid = input(" Enter Patient ID to delete : ")
    flag = 0

    try:
        while True:
            data = pickle.load(file1)
            if data == pid:
                print(" Deleted Patient :",pickle.load(file1))
                pickle.load(file1)
                pickle.load(file1)
                pickle.load(file1)
                flag = 1
            else:
                pickle.dump(data,file2)
    except:
        pass

    file1.close()
    file2.close()

    os.remove('patient.bin')
    os.rename('temp.bin','patient.bin')

    if flag:
        print(" Patient Deleted!")
    else:
        print(" Patient Not Found!")

# ---------------- DOCTOR ----------------

def addDoctor():
    file = open('doctor.bin','ab')

    did = input("\n Enter Doctor ID : ")
    name = input(" Enter Doctor Name : ")
    spec = input(" Enter Specialization : ")

    pickle.dump(did,file)
    pickle.dump(name,file)
    pickle.dump(spec,file)

    file.close()
    print(" Doctor Added!")

def viewDoctors():
    try:
        file = open('doctor.bin','rb')
        while True:
            print("\n ID :",pickle.load(file))
            print(" Name :",pickle.load(file))
            print(" Specialist :",pickle.load(file))
            print("------------------------")
    except:
        print("\n All Doctors Displayed!")
        file.close()

# ---------------- GET METHODS ----------------

def getPatient(pid):
    file = open('patient.bin','rb')
    dataList = []
    try:
        while True:
            data = pickle.load(file)
            if data == pid:
                dataList.append(data)
                dataList.append(pickle.load(file))
                dataList.append(pickle.load(file))
                dataList.append(pickle.load(file))
                dataList.append(pickle.load(file))
    except:
        pass
    file.close()
    return dataList

def getDoctor(did):
    file = open('doctor.bin','rb')
    dataList = []
    try:
        while True:
            data = pickle.load(file)
            if data == did:
                dataList.append(data)
                dataList.append(pickle.load(file))
                dataList.append(pickle.load(file))
    except:
        pass
    file.close()
    return dataList

# ---------------- APPOINTMENT ----------------

def bookAppointment():
    pid = input("\n Enter Patient ID : ")
    pat = getPatient(pid)

    if len(pat) == 0:
        print(" Patient Not Found!")
        return

    print(" Patient Name :",pat[1])

    did = input(" Enter Doctor ID : ")
    doc = getDoctor(did)

    if len(doc) == 0:
        print(" Doctor Not Found!")
        return

    print(" Doctor Name :",doc[1])

    date = input(" Enter Date : ")

    file = open('appointment.bin','ab')
    pickle.dump(pid,file)
    pickle.dump(did,file)
    pickle.dump(date,file)
    file.close()

    print(" Appointment Booked Successfully!")

def viewAppointments():
    try:
        file = open('appointment.bin','rb')
        while True:
            pid = pickle.load(file)
            did = pickle.load(file)
            date = pickle.load(file)

            pat = getPatient(pid)
            doc = getDoctor(did)

            print("\n Patient :",pat[1])
            print(" Doctor :",doc[1])
            print(" Date :",date)
            print("-----------------------------")
    except:
        print("\n All Appointments Displayed!")
        file.close()

# ---------------- MENU ----------------

while True:
    print("""
    ---- Hospital Record System ----

    1. Add Patient
    2. View Patients
    3. Delete Patient
    4. Add Doctor
    5. View Doctors
    6. Book Appointment
    7. View Appointments
    0. Exit
    """)

    ch = int(input(" Enter choice : "))

    if ch == 1:
        addPatient()
    elif ch == 2:
        viewPatients()
    elif ch == 3:
        deletePatient()
    elif ch == 4:
        addDoctor()
    elif ch == 5:
        viewDoctors()
    elif ch == 6:
        bookAppointment()
    elif ch == 7:
        viewAppointments()
    elif ch == 0:
        print(" Exiting...")
        break
    else:
        print(" Invalid Choice!")