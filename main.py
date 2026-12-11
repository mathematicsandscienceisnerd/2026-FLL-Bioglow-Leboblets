# SETUP

# run " echo $SHELL "
# if output is " /bin/zsh ", " run nano ~/.zshrc "
# if output is " /bin/bash ", run " nano ~/.bashrc "
# Inside this file, you want to add these two lines:
# alias runfll='type deactivate >/dev/null 2>&1 && deactivate; source "  REPLACE THIS WITH THE PATH TO YOUR VIRTUAL ENVIRONMENT WHICH CONTAINS PYBRICKSDEV, ETC  "'
# alias startfll='pybricksdev run ble main.py'
# press control O, then enter, then control X.
# then run source " the same file you used in nano, just replace nano with source "
# now the alias should work

# to set up a virtual environment, open your folder in the terminal
# run " python -m venv venv "
# run " source venv/bin/activate "
# now install what you want, I would recomend using pip for this
# then run " echo "$VIRTUAL_ENV/bin/activate" "
# this is the path to your virtual environment I was talking about earlier

# Setup should be complete now. 
# You may need to install some vs-code extensions
# These only need to be ran once.

# TO RUN PROGRAM

# runfll - it is an alias to open the virtual environment
# startfll - it is an alias to run the program.
# turn the robot on and press bluetooth button before starting
# Use side buttons to select a mission and central one to run

# GIT STUFF

# Once you commit, type " git push -u origin main " into the terminal to publish.
# you can run " git fetch --all "
# and then " git reset --hard origin/main "
# This gets whats currently on the github, and puts it in your folder.

from pybricks.hubs import PrimeHub
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.pupdevices import Motor
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch
# Imports all the modules from pybricks we thought we would need. 
# This clears the terminal so it looks clean.

hub = PrimeHub()
# sets up the hub.

ld = Motor(Port.F, positive_direction=Direction.COUNTERCLOCKWISE)
rd = Motor(Port.E, positive_direction=Direction.CLOCKWISE)
# Creates the left drive and right drive motors

rbm = Motor(Port.C)
lbm = Motor(Port.D)
# Creates the right attachment motor and the left attachment motor

AXLE_TRACK = 137
WHEEL_DIAMETRE = 60
# Sets the axel length and the wheel diamtres.
# Caps means constants, and these values should not be changed.

class LebobletsBase(DriveBase):
    
    def _stop_with(self, then):
        self.stop()
        if then == Stop.HOLD:
            ld.hold()
            rd.hold()
        elif then == Stop.BRAKE:
            ld.brake()
            rd.brake()

    def _wait_until_stalled(
        self, speed_tolerance: int = 0, turn_tolerance: int = 0, then=Stop.COAST
    ):
        if speed_tolerance == 0 and turn_tolerance == 0:
            while not self.stalled():
                wait(10)
        else:
            wait(200)
            while True:
                state = self.state()
                if abs(state[1]) <= speed_tolerance and abs(state[3]) <= turn_tolerance:
                    break
                wait(10)
        self._stop_with(then)

    def straight_until_stalled(
        self, speed: int = None, tolerance: int = 0, then=Stop.COAST
    ):
        if speed is None:
            speed = self.settings()[0]
        self.drive(speed, 0)
        self._wait_until_stalled(speed_tolerance=tolerance, then=then)

drive_base = LebobletsBase(ld, rd, wheel_diameter=WHEEL_DIAMETRE, axle_track=AXLE_TRACK)
drive_base.use_gyro(True)

missions = []

def mission(description):
    def decorator(func_ptr):
        missions.append({"func": func_ptr, "desc": description})
        return func_ptr
    return decorator

def reset_robot():
    drive_base.stop()
    lbm.stop()
    rbm.stop()
    wait(50)

    drive_base.reset()
    hub.imu.reset_heading(0)

def mission_selector():
    mission_index = 0
    print("\n")

    print(f"\n[Selected Mission {mission_index + 1}]: {missions[mission_index]['desc']}")

    while True:
        hub.display.char(str(mission_index))
        pressed = hub.buttons.pressed()

        if Button.LEFT in pressed:
            mission_index = (mission_index + 1) % len(missions)
            print(f"\n[Selected Mission {mission_index + 1}]: {missions[mission_index]['desc']}")
            while hub.buttons.pressed():
                wait(20)

        elif Button.RIGHT in pressed:
            mission_index = (mission_index - 1) % len(missions)
            print(f"\n[Selected Mission {mission_index + 1}]: {missions[mission_index]['desc']}")
            while hub.buttons.pressed():
                wait(20)

        elif Button.CENTER in pressed:
            while hub.buttons.pressed():
                wait(20)
            next_index = (mission_index + 1) % len(missions)
            hub.light.on(Color.GREEN)
            timer = StopWatch()
            try:
                timer.resume()
                missions[mission_index]["func"]()
            finally:
                print(f"Time Elapsed: {timer.time()}ms")
                reset_robot()
                hub.light.on(Color.BLUE)
            mission_index = next_index
            print(f"\n[Selected Mission {mission_index + 1}]: {missions[mission_index]['desc']}")

        wait(20)

@mission("Root")
def mission_1():
    drive_base.straight(250)
    # rbm.run_angle(400,-65)
    wait(500)
    drive_base.straight(570)
    lbm.run_angle(50,190)
    lbm.run_angle(400,-190)
    # drive_base.settings(
    #     straight_speed=100,
    #     straight_acceleration=1000,
    #     turn_rate=50,
    #     turn_acceleration=500
    # )
    # rbm.run_angle(50, 20)
    # drive_base.straight(-20)
    # rbm.run_angle(50,80)
    # drive_base.straight(60)
    # rbm.run_angle(50, -40)
    # drive_base.straight(-80)
    # rbm.run_angle(50,-110)
    # drive_base.straight(20)
    # rbm.run_angle(50,85)
    # drive_base.settings(
    #     straight_speed=1000,
    #     straight_acceleration=1000,
    #     turn_rate=400,
    #     turn_acceleration=500
    # )
    drive_base.straight(-800)
    """
    rbm.run_angle(800,170)"""

@mission("Kaytidid 1")
def mission_2():
    drive_base.straight(250)
    rbm.run_angle(300,-30)
    drive_base.straight(440)
    drive_base.turn(-45)
    drive_base.straight(100)
    rbm.run_angle(300,80)
    drive_base.straight(-100)
    rbm.run_angle(300,-80)
    drive_base.turn(-6.5)
    drive_base.straight(100)
    rbm.run_angle(300,80)
    drive_base.straight(-100)
    drive_base.turn(51.5)
    drive_base.straight(-700)
    rbm.run_angle(300,-50)

@mission("Kaytidid 2")
def mission_3():
    drive_base.straight(250)
    rbm.run_angle(300,-30)
    drive_base.straight(440)
    drive_base.turn(-50.5)
    drive_base.straight(100)
    rbm.run_angle(300,80)
    drive_base.straight(-100)
    rbm.run_angle(300,-80)
    drive_base.turn(-6.5)
    drive_base.straight(100)
    rbm.run_angle(300,80)
    drive_base.straight(-100)
    drive_base.turn(60)
    drive_base.straight(-700)
    rbm.run_angle(300,-50)

@mission("Tree+Vine")
def mission_4():
    rbm.run_angle(200, 145)
    drive_base.straight(160)
    drive_base.turn(45)
    drive_base.straight(645)
    drive_base.turn(-46.5)
    wait(500)
    drive_base.straight(-25)
    rbm.run_angle(200, -185)
    drive_base.straight(95)
    rbm.run_angle(100,185)
    drive_base.straight(-45)
    rbm.run_angle(200, -145)
    drive_base.straight(145)
    wait(500)
    drive_base.straight(-15)
    drive_base.straight(30)
    drive_base.straight(-30)
    drive_base.straight(15)
    drive_base.settings(
        straight_speed=100,
        straight_acceleration=1000,
        turn_rate=50,
        turn_acceleration=500
    )
    # rbm.run_angle(200, 130)
    drive_base.straight(-60)
    # drive_base.turn(25)
    # # rbm.run_angle(200, -70)
    # drive_base.straight(-15)
    # drive_base.straight(-100)
    # wait(500)
    # # drive_base.turn(5)
    # # rbm.run_angle(500, -230)
    # drive_base.turn(-5)
    # drive_base.turn(-3)
    # drive_base.straight(130)
    # # rbm.run_angle(500, 50)
    # drive_base.turn(20)
    # drive_base.straight(-60)
    # # rbm.run_angle(500, -70)
    # drive_base.straight(-60)
    drive_base.settings(
        straight_speed=1000,
        straight_acceleration=1000,
        turn_rate=400,
        turn_acceleration=500
    )
    drive_base.straight(-100)
    drive_base.turn(42)
    drive_base.straight(-740)

@mission("Seed+Rock")
def mission_5():
    wait(500)
    drive_base.straight(380)
    drive_base.straight(-380)
    rbm.run_angle(250,-200)
    drive_base.straight(100)
    drive_base.turn(50)
    drive_base.straight(410)
    rbm.run_angle(200,130)
    # rbm.hold()
    # drive_base.straight(285)
    drive_base.settings(
        straight_speed=150,
        straight_acceleration=1000,
        turn_rate=400,
        turn_acceleration=500
    )
    drive_base.straight(-200)
    drive_base.settings(
        straight_speed=1000,
        straight_acceleration=1000,
        turn_rate=400,
        turn_acceleration=500
    )
    drive_base.straight(90)
    rbm.run_angle(250,-70)
    drive_base.straight(-300)
    rbm.run_angle(250,140)

@mission("Drone+Animal")
def mission_6():
    wait(500)
    drive_base.straight(285)
    drive_base.settings(
        straight_speed=100,
        straight_acceleration=1000,
        turn_rate=400,
        turn_acceleration=500
    )
    drive_base.straight(30)
    drive_base.settings(
        straight_speed=1000,
        straight_acceleration=1000,
        turn_rate=400,
        turn_acceleration=500
    )
    drive_base.straight(425)
    drive_base.straight(-55)
    drive_base.turn(-45)
    drive_base.turn(45)
    drive_base.settings(
        straight_speed=1000,
        straight_acceleration=1000,
        turn_rate=400,
        turn_acceleration=500
    )
    drive_base.straight(-320)
    drive_base.turn(-45)
    drive_base.straight(340)
    drive_base.turn(20)
    drive_base.straight(175)
    drive_base.turn(25)
    drive_base.straight(80)
    lbm.run_angle(190,200)
    lbm.run_angle(400,-200)
    drive_base.straight(325)
    drive_base.turn(25)
    drive_base.straight(550)

@mission("Blue side.")
def mission_7():
    # global drive_base
    # lbm.run_angle(500, 90)
    # lbm.run_target(500, 0)
    drive_base.straight(660)
    lbm.run_angle(300, 100)
    drive_base.straight(10)
    lbm.run_angle(300, 80)
    drive_base.straight(15)
    lbm.hold()
    drive_base.straight(55)
    drive_base.turn(45)
    drive_base.straight(75)
    wait(800)

    drive_base.straight(-85)
    drive_base.turn(20)
    drive_base.straight(80)
    drive_base.turn(11)
    drive_base.straight(-175)
    drive_base.turn(30)
    drive_base.straight(-310)
    drive_base.turn(115)
    drive_base.straight(-80)
    drive_base.settings(
        straight_speed=100,
        straight_acceleration=100,
        turn_rate=400,
        turn_acceleration=500
    )
    drive_base.straight(-110)
    drive_base.settings(
        straight_speed=1000,
        straight_acceleration=1000,
        turn_rate=400,
        turn_acceleration=500
    )
    drive_base.straight(95)
    drive_base.turn(95)
    drive_base.straight(-600)
    drive_base.turn(45)
    drive_base.straight_until_stalled(-1000)

@mission("Does support tie.")
def mission_8():
    drive_base.straight(100)
    rbm.run_angle(100,-65)
    drive_base.straight(385)
    rbm.run_angle(250,105)
    drive_base.settings(
        straight_speed=100,
        straight_acceleration=1000,
        turn_rate=400,
        turn_acceleration=500
    )
    # rbm.run_angle(100,45)
    drive_base.straight(-150)
    rbm.run_angle(250,-120)
    drive_base.settings(
        straight_speed=1000,
        straight_acceleration=1000,
        turn_rate=400,
        turn_acceleration=500
    )
    drive_base.straight(-320)
    rbm.run_angle(250,80)
    # # rbm.run_angle(50,-40)
    # drive_base.straight(-80)
    # rbm.run_angle(50,-40)
    # drive_base.straight(-150)
    # rbm.run_angle(100,90)
    # wait(500)
    # rbm.run_angle(100, -95)
    # drive_base.straight(390)
    # rbm.run_angle(100, 65)
    # drive_base.settings(
    #     straight_speed=100,
    #     straight_acceleration=1000,
    #     turn_rate=400,
    #     turn_acceleration=500
    # )
    # drive_base.straight(-165)
    # drive_base.settings(
    #     straight_speed=1000,
    #     straight_acceleration=1000,
    #     turn_rate=400,
    #     turn_acceleration=500
    # )
    # rbm.run_angle(50, -80)
    # wait(500)
    # drive_base.straight(-195)
    # rbm.run_angle(100, 100)

@mission("Drops of the seeds.")
def mission_9():
    wait(500)
    drive_base.straight(290)
    rbm.run_angle(500, -200)
    wait(500)
    drive_base.straight(-290)
    rbm.run_angle(500, 200)
    wait(1000)

@mission("Elder and Window seed")
def mission_10():
    rbm.run_angle(80,-80)
    drive_base.straight(425)
    drive_base.settings(
        straight_speed=100,
        straight_acceleration=1000,
        turn_rate=400,
        turn_acceleration=500
    )
    drive_base.straight(60)
    drive_base.settings(
        straight_speed=1000,
        straight_acceleration=1000,
        turn_rate=400,
        turn_acceleration=500
    )
    rbm.run_angle(80,80)
    drive_base.straight(-480)
    wait(1000)
    rbm.run_angle(80,-40)
    drive_base.straight(30)
    drive_base.turn(-48)
    drive_base.straight(345)
    rbm.run_angle(50,55)
    drive_base.turn(-15)
    drive_base.straight(-420)
    rbm.run_angle(80,-15)
    # lbm.run_angle(500,360)
    # rbm.run_angle(500,360)
    # drive_base.straight(-100)

def main():
    lbm.reset_angle(0)
    rbm.reset_angle(0)
    voltage = hub.battery.voltage()
    percentage = max(0, min(100, (voltage - 6000) * 100 // (8400 - 6000)))
    settings = drive_base.settings()
    print(f"Battery: {str(percentage)}% ({str(voltage)}mV)")
    print(f"Settings: {tuple(settings) if settings else ()}")

    hub.system.set_stop_button(Button.BLUETOOTH)
    hub.display.orientation(Side.BOTTOM)
    hub.light.on(Color.RED if percentage < 75 else Color.BLUE)  
    reset_robot()
    drive_base.settings(
        straight_speed=1000,
        straight_acceleration=1000,
        turn_rate=400,
        turn_acceleration=500
    )
   
    mission_selector()  

main()
