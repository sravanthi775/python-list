numbers = [1, 2, 3, 7, 8, 9, 10, 2, 3]

longest_run = []
current_run = [numbers[0]]

for i in range(1, len(numbers)):
    if numbers[i] == numbers[i - 1] + 1:
        current_run.append(numbers[i])
    else:
        if len(current_run) > len(longest_run):
            longest_run = current_run

        current_run = [numbers[i]]

if len(current_run) > len(longest_run):
    longest_run = current_run

print("Longest increasing run:", longest_run)
print("Length:", len(longest_run))