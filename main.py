import time
# 1. Fix the import case (Capital 'D')
from pysimverse import Drone  

# 2. Update the class instantiation (Capital 'D')
my_drone = Drone()  

# Connect and fly
my_drone.connect()

# Target 1
my_drone.take_off(100)
my_drone.set_speed(1100)
my_drone.move_left(400)
my_drone.move_forward(100)

# Target 2
my_drone.move_forward(250)
my_drone.move_right(900)
#time.sleep(2)

# Target 3
my_drone.move_forward(200)
my_drone.move_right(100)

my_drone.land()
