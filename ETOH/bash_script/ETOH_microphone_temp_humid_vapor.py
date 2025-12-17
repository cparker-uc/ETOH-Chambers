import serial
import time
from datetime import date, datetime

# set up the serial line
ser = serial.Serial('/dev/ttyUSB0',9600)
time.sleep(1)


#https://clouds.eos.ubc.ca/~phil/docs/problem_solving/11-Python-and-External-Hardware/11.04-Reading-a-Sensor-with-Python.html

####
# Was he assuming that each time through the loop is about 1s?
# How correct is that?
####
for i in range(270):  #little lesss than 5min
	b = ser.readline()         # read a byte string
	string_n = b.decode()  # decode byte string into Unicode
	string = string_n.rstrip() # remove \n and \r
	string = string.replace("nan", "0") #replace nan with zero
	
	#space_pos = [i for i in range(len(string)) if string.startswith(" ", i)] # find the position of space
	#v1=float(string[0:space_pos[0]])
	#v2=float(string[space_pos[0]+1:space_pos[1]])
	#v3=float(string[space_pos[1]+1:space_pos[2]])
	#v4=float(string[space_pos[2]+1:len(string)])

	now = datetime.now()
	current_time = now.strftime("%H:%M:%S")

    ####
    # I'm pretty sure the entire space_pos part is unnecessary, and could
    # be replaced with just printing string (horrible var name btw)
    # instead of v1,v2,v3,v4
    ####
	#print(date.today(),current_time,v1,v2,v3,v4)
    print(date.today(), current_time, string)

	time.sleep(0.1)            # wait (sleep) 0.1 seconds
ser.close()
