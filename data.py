# Data cleaning phase

raw = [25,45,-1,35,0,50]

clean = []

for age in raw:

    if age > 0:

      clean.append(age)

    else:

      print('Removed:', age)

print('Cleaned data:', clean)