import time
from machine import Pin, RTC, Timer

print(time.ticks_ms())

dir_pin_A, dir_pin_B, dir_pin_G, dir_pin_T = Pin(4, Pin.OUT), Pin(13, Pin.OUT), Pin(16, Pin.OUT), Pin(17, Pin.OUT)
timer_A, timer_B, timer_G, timer_T, = Timer(0), Timer(1), Timer(2), Timer(3)
dir_pin_A.off(), dir_pin_B.off(), dir_pin_G.off(), dir_pin_T.off()


#передаточное отношение редукторов
gearbox_A = 30
gearbox_B = 30
gearbox_G = 30
gearbox_T = 50

#настройки драйвера микро шаг 1.8/micro_step
micro_step_A = 1.8/16
micro_step_B = 1.8/16
micro_step_G = 1.8/16
micro_step_T = 1.8/16

#Время перемещения осей
opening_minutes = 1 # 1 минута
print(opening_minutes*1000*60)
def driving_time(minutes):
    """Функция для изменения оборотов во время работы, будет подключен вариатор или потанцометр"""
    # В милисекундах 
    return minutes * 1000 * 60

#Углы поворота колен
Alfa = 40.72067666744005
Beta = 71.63918620607413
Gamma = 30.918509538634062
Teta = 30.96375653207352



#Расчет количества шагов:
number_step_A = round(gearbox_A / micro_step_A * Alfa)
number_step_B = round(gearbox_B / micro_step_B * Beta)
number_step_G = round(gearbox_G / micro_step_G * Gamma)
number_step_T = round(gearbox_T / micro_step_T * Teta)
print(number_step_A, number_step_B, number_step_G, number_step_T)



class StepMotor:
    def __init__(self, pin, timer, name):
        self.name = name
        self.pin = pin
        self.timer = timer
        self.step_motor = 0
        self.pause = time.ticks_ms()
        
    def movement(self, step, times):
        current_time = time.ticks_ms()
        interval = driving_time(times) / step if step > 0 else float('inf')
        if current_time >= self.pause and self.step_motor <= step: 
            self.pause += interval
            self.timer.init(mode = Timer.ONE_SHOT, period=2, callback = lambda t: self.pin.on())
            self.step_motor += 1
            #print(self.step_motor, self.name)
        return self.step_motor


motor_A = StepMotor(dir_pin_A, timer_A, 'A')
motor_B = StepMotor(dir_pin_B, timer_B, 'B')
motor_G = StepMotor(dir_pin_G, timer_G, 'G')
motor_T = StepMotor(dir_pin_T, timer_T, 'T')


while True:
    step_A = motor_A.movement(number_step_A, opening_minutes)
    step_B = motor_B.movement(number_step_B, opening_minutes)
    step_G = motor_G.movement(number_step_G, opening_minutes)
    step_T = motor_T.movement(number_step_T, opening_minutes)
    if step_A > number_step_A and step_B > number_step_B and step_G > number_step_G and step_T > number_step_T:
        print(step_A, step_B, step_G, step_T)
        break