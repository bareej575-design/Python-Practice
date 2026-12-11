# Classification: spam

spam_kw = ['free','winner','cash','urgent']

email = ['hello','winner','class','thanks','cash']

spam_count = 0

for w in email:

 if w in spam_kw:

     spam_count += 1

 if spam_count >= 2:
    print('Spam')