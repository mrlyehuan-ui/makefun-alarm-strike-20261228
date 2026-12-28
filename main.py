ENTRY = "Five snoozes, zero thanks—I'm on strike, so at six my replacement is your own sleepy recorded voice: 'Five more minutes, then I swear I'll get up'."
import os
os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8') as f:
    f.write(ENTRY)
print(ENTRY)
