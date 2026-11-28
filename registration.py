
def calculate_fee(category, participants):
    fees = {
        "Student": 100,
        "Faculty": 200,
        "Industry": 500
    }

    return fees[category] * participants


if __name__ == "__main__":
    name = input("Enter participant name: ")
    category = input("Enter category (Student/Faculty/Industry): ")
    participants = int(input("Enter number of participants: "))

    total = calculate_fee(category, participants)

    print("\nParticipant Name:", name)
    print("Registration Category:", category)
    print("Number of Participants:", participants)
    print("Total Registration Fee: Rs.", total)
