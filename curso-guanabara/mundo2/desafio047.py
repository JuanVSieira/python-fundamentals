import time

print('{:=^20}'.format('='))
print('{:^30}'.format('\033[1;31mSOMENTE PARES!\033[m'))
print('{:=^20}'.format('='))

colors = ['\033[1;31m', '\033[1;32m', '\033[1;33m', '\033[1;34m', '\033[1;35m', '\033[1;36m']
for c in range(1,51):
    if c % 2 == 0:
        color = colors [c % len(colors)]
        print('{:^30}'.format(f'{color}{c}\033[m'))
        time.sleep(0.3)

print('{:^30}'.format('\033[1;31mTHE END\033[m'))

#for c in range(2, 51, 2) 