from collections import Counter

leads = [("SV-0001", "hot", "Hindi", "WhatsApp"),
("SV-0002", "warm","Marathi", "website"),
("SV-0003", "hot", "English", "website"),
("SV-0004", "cold", "Hindi", "WhatsApp"),
("SV-0005", "warm", "Marathi", "WhatsApp"),
("SV-0006", "hot", "Hindi", "website"),
("SV-0007", "cold", "Hindi", "WhatsApp")]

print(len(leads))
print(leads[2][1])

counts = {}

for ref, lane, language, source in leads:
    if lane in counts:
        counts[lane] = counts[lane] + 1
    else:
        counts[lane] = 1
        
print(counts)


counts2 = {}
 
for ref, lane, language, source in leads:
    counts2[lane] = counts2.get(lane, 0) + 1

print(counts2)


lanes = []

for ref, lane, language, source in leads:
    lanes.append(lane)  

print(lanes)

counts3 = Counter(lanes)

print(counts3)

print(counts == counts2)
print(counts == counts3)



lead = {"ref" : "SV-0003", "name" : "niks", "lane" : "hot", "language" : "English", "source" : "tally"}

print(lead["name"])
print(lead.get("email", "not given"))
