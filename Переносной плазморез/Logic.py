'''!!!Програма по расчету движения осей плазмореза!!!'''
from parameters import gearboxes, engine_parameters
from main import step_motors
#Кординаты осей


def coordinaters(Alfa, Beta, Gamma, Teta, travel_time):
    number_step_A = gearboxes['Alfa'] / engine_parameters['Alfa'] * Alfa
    number_step_B = gearboxes['Beta'] / engine_parameters['Beta'] * Beta
    number_step_G = gearboxes['Gamma'] / engine_parameters['Gamma'] * Gamma
    number_step_T = gearboxes['Teta'] / engine_parameters['Teta'] * Teta

    A, B, C, D = step_motors(number_step_A, number_step_B, number_step_G, number_step_T, travel_time)
    return A, B, C, D