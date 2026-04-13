
import os
import time

for i in range(3):
    print(f"Abrir bloc de notas {i}")
    os.system("notepad")
    time.sleep(2)
import os
import time

print("1. El proceso fue creado. PID:", os.getpid())

time.sleep(5)
