names = ["ISS", "Tiangong", "Hubble", "Starlink", "Cartosat-3", "Landsat 9", "Sentinel-2A", "GPS", "NavIC", "GSAT", "Aditya-L1"]
altitudes_km = [420, 390, 540, 550, 509, 705, 786, 20200, 35786, 35786, 1500000]

print(names[0])
print(names[-1])
print(names[:3])


highest = altitudes_km[0]

for altitude in altitudes_km:
    if altitude > highest:
        highest = altitude


print(highest)


lowest = altitudes_km[0]

for altitude in altitudes_km:
    if altitude < lowest:
        lowest = altitude

print(lowest)

total = 0

for altitude in altitudes_km:
    total = total + altitude

average = total / len(altitudes_km)

print(average)

print(max(altitudes_km))
print(min(altitudes_km))
print(sum(altitudes_km)/len(altitudes_km))