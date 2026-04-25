content = open('/dev/stdin').read()
with open('/home/runner/work/OLIVES-PHARMACY/OLIVES-PHARMACY/olives-pharmacy.php', 'w') as f:
    f.write(content)
print("Done")
