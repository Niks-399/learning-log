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


refs = ["SV-0001", "EX-0001", "TR-0001", "SV-0002", "CS-0001", "SV-0003", "SV-0003", "EX-0002"]

print(len(refs))

print(len(set(refs)))

sources = set()

for lead in leads:
    sources.add(lead[3])

print(sources)

whatsapp_languages = set()
website_languages = set()

for lead in leads:
    if lead[3] == "WhatsApp":
        whatsapp_languages.add(lead[2])
    
for lead in leads:
    if lead[3] == "website":
        website_languages.add(lead[2])

print(whatsapp_languages)
print(website_languages)

print(whatsapp_languages & website_languages)
print(website_languages - whatsapp_languages)
print(whatsapp_languages - website_languages)