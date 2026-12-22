devices = ['Mobile','Desktop','Tablet','Mobile']

enc = []

for d in devices:

   if d=='Mobile': enc.append(0)

   elif d=='Desktop': enc.append(1)

   else: enc.append(2)
print(enc)   