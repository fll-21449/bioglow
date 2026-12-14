from hub import light_matrix, port, motion_sensor, button
import motor
import motor_pair
import runloop

#f54 ra200 ra-200 b54

SPEED = 70

LEFT_ATTACHMENT = port.D
RIGHT_ATTACHMENT = port.C

async def main():
    # program_number = 0
    # wait until left or right button is pressed
    # if right, program_number is program_number + 1
    # update display to show symbol for program_number

    robot = Biofish()
    robot.reset_angle()

    use_newmain = False

    if use_newmain:
        await newmain(robot)
    else:
        # Make sure this matches the program number in the bottom right.
        PROGRAM_NUMBER = 2
        await runsel(PROGRAM_NUMBER, robot)

async def runsel(program_number, robot):
    if program_number == 1:
        await tractor(robot)
    elif program_number == 2:
        await keystone(robot)
    elif program_number == 3:
        await drawbridge(robot)
    elif program_number == 4:
        await rocky(robot)
    elif program_number == 5:
        await Trident_Jr(robot)
    elif program_number == 6:
        await lidar_scan(robot)
    elif program_number==7:
        await popping_seeds(robot)
    elif program_number==8:
        await buzzcut(robot)

async def newmain(robot):
    sel = 2
    # Infinite loop
    while True:
        # Show current selection
        pixels = [0] * 25
        pixels[sel] = 100
        light_matrix.show(pixels)
        # Wait for button press
        while True:
            if button.pressed(button.LEFT):
                sel = sel - 1
                break
            if button.pressed(button.RIGHT):
                await runsel(sel, robot)
                sel = sel + 1
                break

# M01 drone
async def lidar_scan(robot):
    await robot.drive_backward(65)
    await robot.drive_forward(67) #27
    #await robot.turn_right(110)
    #await robot.drive_forward(36)
    #await robot.turn_left(60)
    #await robot.drive_backward(15)
    #await robot.turn_left(43.5)
    #await robot.drive_backward(8)
    #make sure one is negative, other is positive
    #motor.run(LEFT_ATTACHMENT, 110)
    #motor.run(RIGHT_ATTACHMENT, -110)
    #await motor.run_for_time(LEFT_ATTACHMENT, 500, -700)
    #await robot.turn_right(75)
    #await robot.drive_backward(80)
    #await robot.drive_forward(75) #80
    #wait_4_button(button.LEFT)
    #await robot.turn_right(5)
    #await robot.turn_left(10, small_goal_diff=5)

    #await robot.drive_backward(66, speed = 40)# 67.6 #62
    #await robot.turn_left(35, speed = 500, small_goal_diff=-10) # 35 degrees #40, speed = 500, small_goal_diff=-10
    #await robot.turn_right(35)
    #await robot.drive_forward(66)

# M15 - biocentric architecture
async def tractor(robot):
    #await motor.run_for_time(LEFT_ATTACHMENT, 200, 700)
    await robot.drive_forward(50, speed = 1100) #42
    #await robot.drive_backward(1.5, speed = 100)
    #await robot.drive_backward(1)
    #await motor.run_for_time(LEFT_ATTACHMENT, 1000, -110)
    #await runloop.sleep_ms(1000)
    #await motor.run_for_time(LEFT_ATTACHMENT, 500, 200)
    await runloop.sleep_ms(1000)
    await robot.drive_forward(5, speed = 1100)
    await robot.drive_backward(2)
    #await motor.run_for_time(LEFT_ATTACHMENT, 500, -110)
    #await motor.run_for_time(LEFT_ATTACHMENT, 500, 110)
    #await robot.drive_backward(6, speed = 5)
    await robot.drive_backward(65)

# M08 - vine
async def buzzcut(robot):
    await robot.drive_forward(29)
    await robot.turn_right(48)
    await robot.drive_forward(62)
    await robot.turn_left(38)
    await robot.drive_forward(10)
    wait_4_button(button.LEFT)
   # await motor.run_for_time(RIGHT_ATTACHMENT, 500, -1100)
   # await robot.turn_right(15)
    await robot.drive_backward(10)
    await robot.turn_right(49)
    await robot.drive_backward(90)
    

async def forklift(robot):
    await robot.drive_forward(35)
    await robot.turn_right(50)
    await robot.drive_forward(60)
    await robot.turn_left(50)
    await robot.drive_forward(1.5)
    await motor.run_for_time(RIGHT_ATTACHMENT, 1000, -700)

async def popping_seeds(robot):
    #await robot.drive_forward(1)
    goal = motor.relative_position(RIGHT_ATTACHMENT) - 45
    motor.run(RIGHT_ATTACHMENT, -1110)
    motor.run(LEFT_ATTACHMENT, 1110)
    while motor.relative_position(RIGHT_ATTACHMENT) > goal:
        True
    motor.stop(RIGHT_ATTACHMENT) 
    motor.stop(LEFT_ATTACHMENT)

async def drawbridge(robot):
    await robot.drive_forward(25) #16
    await robot.turn_right(50)
    await robot.drive_forward(57)
    await robot.turn_left(50)
    await robot.drive_forward(8) 
    motor.run(RIGHT_ATTACHMENT, 750)
    await robot.drive_forward(29, speed = 50) #25
    motor.stop(RIGHT_ATTACHMENT)
    motor.run(RIGHT_ATTACHMENT, -500)
    await runloop.sleep_ms(1000)
    await robot.drive_backward(10)
    motor.stop(RIGHT_ATTACHMENT)
    await robot.turn_right(40)
    await robot.drive_backward(90)
   
   

# M12, M13, M06, M07, M11 - MEGA MISSION
async def keystone(robot):
    await robot.drive_forward(45)
    await robot.turn_left(40)
    await robot.drive_forward(25)
    await robot.turn_right(90)
    await robot.drive_forward(32)
    await motor.run_for_time(RIGHT_ATTACHMENT, 1000, -110)
    await robot.drive_backward(30)
    await robot.turn_right(45)
    motor.run_for_time(LEFT_ATTACHMENT, 2000, -110)
    await robot.drive_forward(30.2)
    await motor.run_for_time(LEFT_ATTACHMENT, 2000, 110)
    await motor.run_for_time(LEFT_ATTACHMENT, 1000, -110)
    await robot.drive_backward(23)
    await robot.turn_left(92)
    await motor.run_for_time(LEFT_ATTACHMENT, 185, -110)
    await robot.drive_forward(6)
    await motor.run_for_time(LEFT_ATTACHMENT, 2000, 700)
    await robot.drive_backward(12) #12
    motor.run_for_time(LEFT_ATTACHMENT, 1000, 110)
    await robot.turn_left(70)
    await robot.drive_forward(33)
    await robot.turn_right(120)
    await robot.simple_drive_forward(27, speed = 20)
    await robot.drive_backward(21) #20
    motor.run_for_time(LEFT_ATTACHMENT, 2000, -110)
    await robot.turn_left(98)
    await robot.drive_backward(20,speed = 100)
    await robot.drive_forward(28)
    await robot.turn_left(45)
    await robot.drive_forward(31)
    await robot.turn_left(30)
    motor.run_for_time(LEFT_ATTACHMENT, 1000, 110)
    await robot.drive_forward(70)
    #await motor.run_for_time(LEFT_ATTACHMENT, 2000, 700)#added for seeds
    #motor.run_for_time(LEFT_ATTACHMENT, 2000, 700)#added for seeds
    await robot.turn_left(30)
    await robot.drive_forward(40)

# M03 - flip the rock
async def rocky(robot):
    await robot.drive_backward (24, speed=40)
    # wait_4_button(button.LEFT)
    await robot.drive_forward(40)

# M04, M05 - lucky leaves and reaching roots
async def Trident_Jr(robot):
    await motor.run_to_absolute_position(port.C,253,1110)
    await motor.run_to_absolute_position(port.D,75,1110)
    wait_4_button(button.LEFT)
    await motor.run_to_absolute_position(port.C,253,1110)
    await motor.run_to_absolute_position(port.D,75,1110)
    await robot.drive_forward(38)#(73)
    #wait_4_button(button.LEFT)
    await robot.turn_right(20)
    await robot.drive_forward(33)
    await robot.turn_left (65)
    #wait_4_button(button.LEFT)
    await robot.drive_forward(23)
    #wait_4_button(button.LEFT)
    await motor.run_for_degrees(LEFT_ATTACHMENT, 45, 300)
    await robot.drive_backward(5)
    await robot.turn_right (45)
    #wait_4_button(button.LEFT)
    await robot.drive_forward(10)
   # wait_4_button(button.LEFT)
    await motor.run_for_degrees(RIGHT_ATTACHMENT,-270,1100)
   # wait_4_button(button.LEFT)
    await robot.drive_backward(100, speed=100)


def wait_4_button(b):
    while True:
        if button.pressed(b):
            return


class Biofish:
    def __init__(self):
        self.wheel_circumference = 18 # cm
        # driving motors
        self.left_motor = port.A
        self.right_motor = port.E
        self.motor_pair = motor_pair.PAIR_1
        motor_pair.pair(self.motor_pair, self.left_motor, self.right_motor)

    def show_state(self):
        print("current angle: {} / angle goal: {}".format(self.get_yaw(), self.angle_goal))

    async def simple_drive_backward(self, distance, speed = SPEED):
        distance_in_degrees = int(distance * (360.0 / (self.wheel_circumference)))
        await motor_pair.move_for_degrees(self.motor_pair, -distance_in_degrees, 0, velocity = speed*10)

    async def simple_drive_forward(self, distance, speed = SPEED):
        distance_in_degrees = int(distance * (360.0 / (self.wheel_circumference)))
        await motor_pair.move_for_degrees(self.motor_pair, distance_in_degrees, 0, velocity = speed*10)


    # drive_forward tells the robot to drive in a
    # straight line "distance" centimeters forwards.
    async def drive_forward(self, distance, speed = SPEED):
        distance_in_degrees = distance * (360.0 / (self.wheel_circumference))
        start_position = motor.relative_position(self.right_motor)
        goal_position = start_position + distance_in_degrees
        small_goal = goal_position - 7 * (360.0 / (self.wheel_circumference))
        while motor.relative_position(self.right_motor) < small_goal:
            motor_pair.move(self.motor_pair, self.correction(),velocity = speed*10)
        while motor.relative_position(self.right_motor) < goal_position:
            motor_pair.move(self.motor_pair, self.correction(),velocity = 100)
        motor_pair.stop(self.motor_pair)

    async def drive_backward(self, distance, speed = SPEED):
        # convert distance (centimeters) to degrees
        distance_in_degrees = distance * (360.0 / (self.wheel_circumference))
        start_position = motor.relative_position(self.right_motor)
        goal_position = start_position - distance_in_degrees
        # plus sign before the seven used to be a minus sign
        small_goal = goal_position + 7 * (360.0 / (self.wheel_circumference))
        while motor.relative_position(self.right_motor) > small_goal:
            motor_pair.move(self.motor_pair, -self.correction(),velocity = -speed*10)
        while motor.relative_position(self.right_motor) > goal_position:
            motor_pair.move(self.motor_pair, -self.correction(),velocity = -100)
        motor_pair.stop(self.motor_pair)

    async def turn_left(self, degrees, speed = 25, small_goal_diff=20):
        if speed>50:
            speed = 50
        self.angle_goal = self.angle_goal + degrees
        small_goal = self.angle_goal - small_goal_diff
        motor_pair.move_tank(self.motor_pair, -speed*10, speed*10)
        while self.get_yaw()<small_goal:
            # wait
            True
        motor_pair.move_tank(self.motor_pair, -100, 100)
        while self.get_yaw()<self.angle_goal:
            True
        motor_pair.stop(self.motor_pair)

    async def turn_right(self, degrees, speed = 25):
        if speed>50:
            speed = 50
        self.angle_goal = self.angle_goal - degrees
        small_goal = self.angle_goal + 20
        motor_pair.move_tank(self.motor_pair, speed*10, -speed*10)
        while self.get_yaw()>small_goal:
            # wait
            True
        motor_pair.move_tank(self.motor_pair, 100, -100)
        while self.get_yaw()>self.angle_goal:
            True
        motor_pair.stop(self.motor_pair)

    def correction(self):
        correction = self.get_yaw() - self.angle_goal
        correction *= 5
        if correction < -50:
            correction = -50
        if correction > 50:
            correction = 50
        return int(correction)

    # reset_angle tells the robot that it is currently facing
    # the right direction. Call this at the beginning of each
    # program and after the robot squares itself up on an
    # object.
    def reset_angle(self):
        self.angle_goal = 0
        motion_sensor.reset_yaw(0)

    def get_yaw(self):
        yaw, _, _ = motion_sensor.tilt_angles()
        return yaw/10

runloop.run(main())
