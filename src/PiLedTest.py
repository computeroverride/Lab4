# System imports
from pdb import main
import time

from hal import hal_led as led
from hal import hal_input_switch as switch



def blink_led(delay):
    led.set_output(0,1)
    time.sleep(delay)
    
    led.set_output(0,0)
    time.sleep(delay)
    

def main():
    led.init()
    switch.init()
    i=0
    while(1):
        if switch.read_slide_switch():
            i=0
            blink_led(0.2)
        elif i!=50:
            blink_led(0.05)
            i+=1
        led.set_output(0,0)
            



if __name__ == "__main__":
    main()