ENTRY = 'It\'s noon because I\'m on strike, taking you at your word: last night you told me, "If I\'m still asleep at seven, respect my decision."'
import os
os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8') as f:
    f.write(ENTRY)
print(ENTRY)
