numbers = [int(n) for n in input_day1.split()]

#PART 1

number_dict = []
unique_numbers = []

for number in numbers:

    if number in unique_numbers:
            continue
    else:
            count = numbers.count(number)
            unique_numbers.append(number)

            if count < 6:
                continue
    number_dict.append({"number":number, "count":count})


#print(number_dict)

answer1 = 914 * 162 * 354

print(f"Answer to Part 1 is {answer1}")

# PART 2

number_dict2 = []
unique_numbers2 = []

for number in numbers:

    if number in unique_numbers:
            continue
    else:
            count = numbers.count(number)
            unique_numbers2.append(number)
            if count > 2:
                continue
    number_dict2.append({"number":number, "count":count})


#print(number_dict)

answer2 = 589 * 112 * 332

print(f"Answer to Part 2 is {answer2}")





    


