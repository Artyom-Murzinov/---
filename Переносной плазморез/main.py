import time
#Время перемещения осей
print(time.time()*1000)
def driving_time(minutes):
    """Функция для изменения оборотов во время работы, будет подключен вариатор или потанцометр"""
    # В милисекундах 
    return minutes * 1000 * 60



class StepMotor:
    def __init__(self, pin, timer, name):
        self.name = name
        self.pin = pin
        self.timer = timer
        self.step_motor = 0
        self.pause = time.time() * 1000
        
    def movement(self, step, times):
        current_time = time.time() * 1000
        interval = driving_time(times) / step if step > 0 else float('inf')
        if current_time >= self.pause and self.step_motor <= step: 
            self.pause += interval
            #self.timer.init(mode = Timer.ONE_SHOT, period=2, callback = lambda t: self.pin.on())
            self.step_motor += 1
            #print(self.step_motor, self.name)
        return self.step_motor
    


def step_motors(motor__A, motor__B, motor__G, motor__T, timer):
    PIN_A, PIN_B, PIN_G, PIN_T = 1, 2, 3, 4
    timer_A, timer_B, timer_G, timer_T = 1,2,3,4
    motor_A = StepMotor(PIN_A, timer_A, 'A')
    motor_B = StepMotor(PIN_B, timer_B, 'B')
    motor_G = StepMotor(PIN_G, timer_G, 'G')
    motor_T = StepMotor(PIN_T, timer_T, 'T')
    start = time.time() * 1000
    
    while True:
        step_A = motor_A.movement(motor__A, timer)
        step_B = motor_B.movement(motor__B, timer)
        step_G = motor_G.movement(motor__G, timer)
        step_T = motor_T.movement(motor__T, timer)
        if step_A > motor__A and step_B > motor__B and step_G > motor__G and step_T > motor__T:
            break
    #print(f'{step_A}, {step_B}, {step_G}, {step_T}hsr')
    return step_A, step_B, step_G, step_T