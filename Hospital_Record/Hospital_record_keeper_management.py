'''
Hospital Record Keeper
--------------------------------------
Patient (PID , pname , page , pdisease , pmobile)
Doctor (DID , dname , specialist)
Appointment (PID , DID , date)

1- Add patient
2- view all patient 
3- delete patient
4- Add doctors
5- view doctors
6- Book Appointment
7- view appointment
0- Exit
'''
# A METHOD TO ADD A PATIENT INFORMATION
def addpatient():
    file = open('patient.bin','ab')
    
    file.close()
# DASHBOARD
while True:
    print('''
    1- Add patient
    2- view all patient 
    3- delete patient
    4- Add doctors
    5- view doctors
    6- Book Appointment
    7- view appointment
    0- Exit
    ''')
    ch = int(input("\t\n Enter your choice :"))
    if ch == 0:
        print("\n\t\t Exiting")
        break
    elif ch == 1:
        addpatient()
    
