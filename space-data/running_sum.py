
nums = [3, 1, 2, 10, 1]

total = 0
final_output = []

for number in nums:
    total = total + number
    final_output.append(total)

print(final_output)

leads_per_day = [4, 0, 7, 3, 5, 2, 1]
numbered_days = [1, 2, 3, 4, 5, 6, 7]
total_leads = 0

for leads, day in zip(leads_per_day, numbered_days, strict=True):
    total_leads = total_leads + leads 
    print(f"Day {day}: {total_leads} ")

