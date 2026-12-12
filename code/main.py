# My code currently uses some hardcoded values that I will need to change once I have the hardware and callibrate them acc to it

# importing the required libraries
import time
import pwmio
import board
# defining the pins of the arm - i will change it according to the wiring later
base_pin = board.D0
shoulder_pin = board.D1
elbow_pin = board.D2
gripper_pin = board.D3
# defining these pins as pwm out pins
base = pwmio.PWMOut(base_pin,frequency = 50,duty_cycle = 0)
shoulder = pwmio.PWMOut(shoulder_pin,frequency = 50,duty_cycle = 0)
elbow = pwmio.PWMOut(elbow_pin,frequency = 50,duty_cycle = 0)
gripper = pwmio.PWMOut(gripper_pin,frequency = 50,duty_cycle = 0)
# now wwriting a function for setting angle
def set_angle(servo,angle):
    angle = max(0,min(180,angle)) # for 180 degree servos
    pulse_ms = 0.5 + (angle/180)*2
    servo.duty_cycle = int(pulse_ms/20*65535) # from calculation (basically it is 20ms period at 50 Hz)

ang = {"base":90,"shoulder":90,"elbow":90,"gripper":90} # currently keeping it at 90 but will change it depending on the orientation in asssembly
servos = {"base":base,"shoulder":shoulder,"elbow":elbow,"gripper":gripper}

# the main function responsible for moving the arm from one place to the other.
def move_to(target,step=1,delay=0.02):
    while any(ang[j] != target[j] for j in target):
        for j in target:
            if ang[j]<target[j]:
                ang[j] = min(ang[j] + step,target[j])
            elif ang[j]>target[j]:
                ang[j] = max(ang[j] - step,target[j])
            set_angle(servos[j],ang[j])
        time.sleep(delay)

# defining the positions - these angles are not final and I will change them as per the hardware 
start = {"base":90,"shoulder":90,"elbow":90,"gripper":90}
end = {"base":135,"shoulder":110,"elbow":70,"gripper":0 }

# to start from the start position 
for j in servos:
    set_angle(servos[j],ang[j])
time.sleep(2)

# the main loop of the arm between the positions
while True:
    move_to(end)
    time.sleep(3)
    move_to(start)
    time.sleep(3)
