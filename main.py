class Person : 
    def __init__(self, id, name, age, gender):
        self.__id = id
        self.__name = name
        self.__age = age
        self.__gender = gender

    def get_id(self):
        return self.__id
        
    def get_name(self):
        return self.__name
    
    def show_info(self):
        return f"ID : {self.__id} \nName : {self.__name} \nAge : {self.__age} \nGender :{self.__gender} \n"
    
    
    def update_info(self, new_id, new_name, new_age, new_gender):
        self.__id = new_id
        self.__name = new_name
        self.__age = new_age
        self.__gender = new_gender
        print("Info have been updated successfully")


class Patient(Person) :
    def __init__(self, id, name, age, gender, medical_record =None, appointments = None):

        super().__init__(id, name, age, gender)
        self.__medical_record = medical_record if medical_record else[]
        self.__appointments = appointments     if appointments else[]  


    def show_info(self):
        main_info = super().show_info() 
        return f"{main_info}Medical record : {self.__medical_record}\nAppointments : {self.__appointments}"
    
    
    def update_info(self, new_id, new_name, new_age, 
                new_gender, new_medical_record ,new_appointments):
        
        super().update_info(new_id, new_name, new_age, new_gender)

        self.__medical_record = new_medical_record
        self.__appointments = new_appointments


  
class Staff(Person):
    def __init__(self, id, name, age, gender,salary):
        super().__init__(id, name, age, gender)
        self.__salary = salary

    def show_info(self):
        main_info = super().show_info() 
        return f"{main_info}Salary : {self.__salary}"    
    
    def update_info(self, new_id, new_name, new_age, 
                    new_gender, new_Salary):
        
        super().update_info(new_id, new_name, new_age, new_gender)
        self.__salary = new_Salary



class Doctor(Staff):
    def __init__(self, id, name, age, gender, salary, specialization): 
        super().__init__(id, name, age, gender, salary)
        self.__specialization = specialization

    def show_info(self):
        main_info = super().show_info() 
        return f"{main_info} \nspecialization : {self.__specialization } "    


class Nurse(Staff):
    def __init__(self, id, name, age, gender, salary):
        super().__init__(id, name, age, gender, salary)

    def show_info(self):
        main_info = super().show_info() 
        return f"{main_info}"    
        

class Hospital:
    def __init__(self, name):
        self.__name = name
        self.__doctors = []
        self.__nurses = []
        self.__patients = []


    #       Getters <--

    def get_doctors(self):
        return self.__doctors
    
    def get_nurses(self):
        return self.__nurses
    
    def get_patients(self):
        return self.__patients
    

    #      Add Methods <--

    def add_doctor(self, doctor):
        if self.__exists(self.__doctors, doctor.get_id()):
            print("Doctor ID already exists")
            return
        self.__doctors.append(doctor)

    def add_nurse(self, nurse):
        if self.__exists(self.__nurses, nurse.get_id()):
            print("Nurse ID already exists")
            return
        self.__nurses.append(nurse)

    def add_patient(self, patient):
        if self.__exists(self.__patients, patient.get_id()):
            print("Patient ID already exists")
            return
        self.__patients.append(patient)

    # --> Assign Nurse to Doctor <--

    def assign_nurse_to_doctor(self, nurse_id, doctor_id):
        nurse = self.__find(self.__nurses, nurse_id)
        doctor = self.__find(self.__doctors, doctor_id)

        if not nurse or not doctor:
            print("Nurse or Doctor not found")
            return

        print(
            f"Nurse {nurse.get_name()} is now assisting "
            f"Dr. {doctor.get_name()}" )
        

    # helpers methods <--
    def __exists(self, collection, id):
      for item in collection:
        if item.get_id() == id:
            return True
      return False

    def __find(self, collection, id):
      for item in collection:
        if item.get_id() == id:
            return item
      return None       






def menu():
    
    print("╔══════════════════════════════════════╗")
    print("║                                      ║")
    print("║ Welcome To Hopital Management System ║")
    print("║                                      ║")
    print("╚══════════════════════════════════════╝")
    print("1. Add Doctor")
    print("2. Add Nurse")
    print("3. Add Patient")
    print("4. Assign nurse to doctor")
    print("5. Show Info")
    print("0. Exit")


def main():

    hospital=Hospital("hospital")

    doctors = hospital.get_doctors()
    nurses = hospital.get_nurses()
    patients = hospital.get_patients()



    while True:
        menu()
        choice = input("Choose an option: ")

        # To Add Doctor <--
        if choice == "1":
            id = int(input("Doctor ID: "))
            name = input("Name: ")
            age = int(input("Age: "))
            gender = input("Gender: ")
            salary = float(input("Salary: "))
            specialization = input("Specialization: ")
            

            doctor = Doctor(id, name, age, gender, salary, specialization)
            hospital.add_doctor(doctor)
            print("Doctor has been added successfully.")

        # To Add Nurse <--
        elif choice == "2":
            id = int(input("Nurse ID: "))
            name = input("Name: ")
            age = int(input("Age: "))
            gender = input("Gender: ")
            salary = float(input("Salary: "))

            nurse = Nurse(id, name, age, gender, salary)
            hospital.add_nurse(nurse)
            print("Nurse has been added successfully.")

        # To Add Patient <--
        elif choice == "3":
            id = int(input("Patient ID: "))
            name = input("Name: ")
            age = int(input("Age: "))
            gender = input("Gender: ")
            medical_record = input("Medical record: ")
            appointment = input("Appointments: ")

            patient = Patient(id, name, age, gender, medical_record,appointment)
            hospital.add_patient(patient)
            print(f"Patient has been added successfully with appointment: {appointment}.")

        # To Assign Nurse to Doctor <--
        elif choice == "4":
            nurse_id = int(input("Nurse ID: "))
            doctor_id = int(input("Doctor ID: "))

            hospital.assign_nurse_to_doctor(nurse_id, doctor_id)

        # To Show Info <--
        elif choice == "5":
            print("1. Doctors")
            print("2. Nurses")
            print("3. Patients")
            print("4. Appoinmetns")
            
            choice_2 = input("which Info would you like to see ? ")

            if choice_2 =="1" :
              if not doctors:
                    print("No doctors found.")
              else:
                    print("Doctors Info: ")
                    for doctor in doctors:
                        print(doctor.show_info())

            elif choice_2 == "2" :
                if not nurses:
                    print("No nurses found.")
                else:
                    print("Nurses Info: ")
                    for nurse in nurses:
                        print(nurse.show_info())
               

            elif choice_2 == "3" :
                if not patients:
                    print("No patients found.")
                else:
                    print("patients Info : ")
                    for patient in patients:
                        print(patient.show_info())

            else:
                print("Invalid choice, try again.")




        #  Exit  <--
        elif choice == "0":
            print("Exiting system........")
            break

        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()