import time 

print('{:=^50}'.format('='))
print('{:^56}'.format('\033[4;33m🎉🎉FOGOS DE ARTIFÍCIO🎉🎉\033[m'))
print('{:=^50}'.format('='))

for i in range(3):
    print('{:^60}'.format('\033[1;36mSubindo foguete...  🚀\033[m'))
    time.sleep(0.6)

colors = ['\033[1;31m', '\033[1;32m', '\033[1;33m', '\033[1;34m', '\033[1;35m']
for c in range(10, -1, -1):
    color = colors[c % len(colors)]
    print('{:^61}'.format(f'{color}{c}\033[m'))
    time.sleep(1)


time.sleep(0.5)
print('{:^60}'.format('\033[1;31mKABUUM 💥💥💥 \033[m'))
time.sleep(0.4)
print('{:^61}'.format('\033[1;35mBOOM 💣💣💣 \033[m'))
time.sleep(0.4)
print('{:^60}'.format('\033[1;34mCRASH 🌋🌋🌋 \033[m'))
time.sleep(0.5)
print('{:^57}'.format('\033[1;33m🔥🔥🔥 FIM DO SHOW 🔥🔥🔥 \033[m'))