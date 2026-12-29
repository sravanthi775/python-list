nested_list = [1, [2, 3], [4, [5, 6]], 7]

flat_list = []

def flatten(items):
    for item in items:
        if isinstance(item, list):
            flatten(item)
        else:
            flat_list.append(item)

flatten(nested_list)

print("Flattened list:", flat_list)