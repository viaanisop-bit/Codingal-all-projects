#PArt 1
total_chores = 4
original_count = total_chores
print(f"you have {original_count} chores to finish today!\n")

#Part 2
completed_count = 0
chore_num = 1

#Part 3
while chore_num <= total_chores:

#part 4
    if chore_num == 1: next_chore = "make your food "
    elif chore_num == 2: next_chore = "feed the pet"
    elif chore_num == 3: next_chore = "take the trash out "
    else: next_chore = "wash the dishes"

    answer = input(f"have you finished: {next_chore}?(yes/no):")

#part 5
    if answer == "yes":
        completed_count += 1
        chore_num += 1
        print("great job ! chores completed")
    else:
        print("okay finish it and check again")

#part 6 
    print("chores remaining:",total_chores - completed_count)
    print()

    #part 7 
    print("====ALL CHORES COMPLETED====")
    print("Great work finishing your enture check;ist today!\n")

    #part 8
    print("now lets safely peek at an infinate loop...")
    test_value = 0
    safety_counter = 0
    while test_value <=0:
        print("this condition never changes,  so this would run forever!")
        safety_counter += 1
        if safety_counter == 3:
            print("(stopping here on purpose - a real infinative loop nver stops on its own!)")
            break
        #part 9 
print("\n==== CHORE CHECKLIST SUMMARY =====")
print("CHORES ASSIGNED TODAY:",original_count)
print("chores completed:", completed_count)
print("=============")