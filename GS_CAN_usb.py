import can
import time
from candle import CandleBus
import threading
  


bus = can.Bus(interface='candle', channel=0, bitrate=500000,receive_own_messages=False)   
msg = can.Message(arbitration_id=0xAAAAA, data=[0xBB, 0xAA], is_extended_id=True)
# This interface is optimized for candleLight firmware and often bypasses 
# the 'Access Denied' errors seen with raw gs_usb.

def SendCL():
    cnt = 0
    while 1:            
        bus.send(msg)
        print(f"{cnt}Message sent successfully!")
        cnt = cnt +1           


            # This interface is optimized for candleLight firmware and often bypasses 
# the 'Access Denied' errors seen with raw gs_usb.
def RecevieCL():

                while 1:
                    msg = bus.recv()
                    print(msg)

threading.Thread(target=SendCL).start()
threading.Thread(target=RecevieCL).start()