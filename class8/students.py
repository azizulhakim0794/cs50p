# python3 students.py

class Students:

    def __init__(self, name, house):
        if not name:
            raise ValueError("Missing Name")
        if house not in ["Dhaka", "Khulna", "Chottograme", "Barishal", "Mymansing"]:
            raise ValueError("Missing House place")
        self.name = name
        self.house = house

        # print(self.name, self.house)
        print(name, house)



def main():
    students = get_students()
    print(f"students name is {students.name} and the stduent is from {students.house}")



def get_students():
    name = input("Enter Your name: ")
    house = input("Enter Your house: ")

    # students = Students(name=name,house=house)

    return Students(name=name,house=house)



if __name__ == "__main__":
    main()