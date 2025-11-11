# - Task One - #

def taskone():
    player_health = 100
    def take_damage(health):
        health += -20
        print("Player took damage!")
        return health

    player_health=take_damage(player_health)
    print(f"Player health is: {player_health}")
# taskone()


# - Task Two - #

def task2():
    total_actions = 0
    player_level = 1

    while player_level < 4:
        print(f"Processing Level {player_level}...")

        for action in range(player_level):
            total_actions = total_actions + 1

        player_level = player_level + 1

    print(f"Total actions: {total_actions}")
    # predicted value is 6 (correct)
# task2()


# - Task Three - #

def task3():
    log_data= "SCORE:Player_1:2500"
    parsed_data=log_data.split(":")
    print(parsed_data)
    print(parsed_data[1])
    print(parsed_data[2])
# task3()


# - Task Four - #

def task4():
    questions = ["What is 2+2?", "What is the capital of France?", "What keyword defines a function?"]
    answers = ["4", "Paris", "def"]
    score=0
    for i in range(len(questions)):
        user_answer=input(questions[i])
        if user_answer==answers[i]:
            print("Correct!")
            score+=1
        else:
            print("Wrong")

    print(f"Your score is {score}")
# task4()


# - Task Five - #

def task5():
    phonebook={}
    phonebook["Alice"] = "555-1234"
    phonebook["Bob"] = "555-5678"
    name=input("Who do you want to look up")
    print(phonebook[name])
    phonebook["Charlie"] = "555-9999"

    for name,number in phonebook.items():
        print(name,number)

# task5()


# - Extra Challenge - #

def challenge():
    module_prerequisites={}
    module_prerequisites["CIS1702"]=[]
    module_prerequisites["CIS1000"]=["CIS1702"]
    module_prerequisites["CIS1001"]=["CIS1702"]
    module_prerequisites["CIS2000"]=["CIS1000","CIS1702"]
    module_prerequisites["MTH1001"]=[]
    module_prerequisites["CIS2005"]=["CIS1000","MTH1001"]

    student_database={}
    student_database["s12345"]={"Alice":["CIS1702","MTH1001"]}
    student_database["s67890"]={"Bob":["CIS1702","CIS1001"]}
    student_database["s54321"]={"Charlie":["MTH1001"]}

    def can_enroll(student_id,module_code):
        if student_id not in student_database:
            print("ID not recognised")
            return False
        elif module_code not in module_prerequisites:
             print("ID not recognised")
             return False
        prerequisites=module_prerequisites[module_code]
        modules=student_database[student_id]






challenge()