import time 

while True:
    choice = input('Do you want to start the timer?: y/n: ')
    if 'y' in choice.lower():
        hour = int(input('Number of hours: '))
        minutes = int(input('Number of minutes: '))
        second = int(input('Number of second: '))
        total = hour * 60 * 60 + minutes * 60 + second
        print('The timer starts.')
        time.sleep(1)
        while total>=1:
            print(total)
            total -= 1
            time.sleep(1)
        print('The timer was set.')
    elif 'n' in choice.lower():
        print('exit')
    else:
        print('Your request is incorrect.')
    