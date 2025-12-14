from HWMonitor import *
from SerialArduino import *
import time

hwmonitor = HWMonitor("http://localhost:8085/data.json")
#print(hwmonitor.get_data())
serialarduino = SerialArduino()



while(True):
    serialarduino.send(hwmonitor.get_data())
    #print(hwmonitor.get_data())
    time.sleep(1)

