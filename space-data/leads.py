refs = ["SV-0001", "EX-0001", "TR-0001", "SV-0002", "CS-0001", "SV-0003", "SV-0003", "EX-0002"]
land_acres = [5, 0, 0, 3, 0, 10, 10, 0]
big_farms = []

for i in range(len(land_acres)):
    if land_acres[i] >= 5:
        big_farms.append(refs[i])

print(big_farms)
print(len(big_farms))


for i in range(len(land_acres)):
    print(refs[i], land_acres[i])

for ref, size in zip(refs, land_acres, strict=True):
    print(ref, size)
    
total = 0
count = 0
for land in land_acres:
    if land > 0:
        total = total + land 
        count = count + 1

print(total / count)