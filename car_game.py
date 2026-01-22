command=""
started=False
while True:
    command=input(">").upper()
    if command=="START":
        if started:
            print("Car is already started")
        else:
            started = True
            print("Car is started")
    elif command=="STOP":
        if not started:
            print("Car is already stopped")
        else:
            started=False
            print("Car is stopped")
    elif command=="QUIT":
        break
    elif command=="HELP":
        print('''
Type 'Start' to start the car
Type 'Stop' to stop the car
Type 'Quit' to exit ''')
    else:
        print("I don't understand ")
