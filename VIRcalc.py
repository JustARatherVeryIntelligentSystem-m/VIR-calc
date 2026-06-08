que = input('What are you looking for? (voltage, resistor, current): ')

if que == 'voltage':
    cur = float(input('Enter Current: '))
    res = float(input('Enter Resistance: '))
    print(cur * res)

elif que == 'resistor':
    vol = float(input('Enter Voltage: '))
    cur = float(input('Enter Current: '))
    print(vol / cur)

elif que == 'current':
    vol = float(input('Enter Voltage: '))
    res = float(input('Enter Resistance: '))
    print(vol / res)

else:
    print('N/A')