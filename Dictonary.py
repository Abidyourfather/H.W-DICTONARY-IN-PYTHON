def check_value_frequency(test_dictionary, target_value):

    count = 0

    for value in test_dictionary.values():

        if value == target_value:
            count += 1

    return count


test_dict = {
    'A': 100,
    'B': 200,
    'C': 100,
    'D': 300,
    'E': 100,
    'F': 400,
    'G': 200,
    'H': 100
}

value1 = 100
value2 = 200
value3 = 500


frequency_1 = check_value_frequency(test_dict, value1)
frequency_2 = check_value_frequency(test_dict, value2)
frequency_3 = check_value_frequency(test_dict, value3)


print(f"Test Dictionary: {test_dict}")

print(f"The frequency value of {value1} is: {frequency_1}")
print(f"The frequency value of {value2} is: {frequency_2}")
print(f"The frequency value of {value3} is: {frequency_3}")


one_liner_count = sum(1 for value in test_dict.values() if value == value1)
print(f"\nOne-liner check for {value1}: {one_liner_count}")