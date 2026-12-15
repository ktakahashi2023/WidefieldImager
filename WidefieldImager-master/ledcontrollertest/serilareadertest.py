import time
import csv
import serial,csv
import pandas as pd
#excel stuff
from time import gmtime, strftime
resultFile=open('MyData.csv','w')
#end excel stuff
 
ser = serial
try:
  ser = serial.Serial("COM4", 1000000, timeout=1)

except serial.serialutil.SerialException:

  ser.close()
  ser.open()


try:
    while True:
        # uses the serial port
        data = ser.readline().decode('utf-8').rstrip()
        if len(data)>0 and isinstance(data,str):
            data=float(data)

     
        #excel stuf
        RESULT=[[data,strftime("%Y-%m-%d %H:%M:%S", gmtime())]]
        wr = csv.writer(resultFile, dialect='excel')
        wr.writerows(RESULT)
        #end excel 
except KeyboardInterrupt:
    pass
        

resultFile.close()


df = pd.read_csv('MyData.csv',header=None)
df[0].plot()