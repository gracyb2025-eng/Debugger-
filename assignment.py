def clean_database(record_ids):
# Requirement: Remove all odd numbers from the list
    for record_id in record_ids:
        if record_id % 2 != 0:
            record_ids.remove(record_id)
    return record_ids
# Test Case
data = [1, 3, 4, 6, 7, 9, 10]
cleaned = clean_database(data)
print(f"Final List: {cleaned}")
# EXPECTED: [4, 6, 10]
# ACTUAL: [3, 4, 6, 9, 10]

# Observation
# index 1 when 1 was removed from the list
# the index of the remaining items is changed to the index of the removed items
# because the pointer had already counted the index that the item was, so if the item is removed it continues to count the next index so it will skip the item that takes on the previous position of the index 

#Modifying the original list
def clean_database(record_ids):
    # Loop backwards to safely remove odd numbers
    for i in range(len(record_ids) - 1, -1, -1):
        if record_ids[i] % 2 != 0:
            record_ids.pop(i)
    return record_ids

# Test Case
data = [1, 3, 4, 6, 7, 9, 10]
cleaned = clean_database(data)
print(f"Final List: {cleaned}")
# EXPECTED: [4, 6, 10]


#creating a new list
def clean_database(record_ids):
    # Use list comprehension to filter out odd numbers
    return [record_id for record_id in record_ids if record_id % 2 == 0]

# Test Case
data = [1, 3, 4, 6, 7, 9, 10]
cleaned = clean_database(data)
print(f"Final List: {cleaned}")
# EXPECTED: [4, 6, 10]

