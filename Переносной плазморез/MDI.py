'''!!!Программа преобразовывает в читаемый код!!!'''
import re
import textcase
from mathematics import counts_angles
from Logic import coordinaters


with open ("nc_programm/test.nc", 'r') as file:
    nc_file = file.readlines()
coordinates = {'X': 500, 'Y':0, 'Z':500, 'A':0, 'B':0, "C":0, "F":0}
shot_end={}
zero_angles = (180, 90, 90, 0, 0)
for shot in nc_file:
    gcode = textcase.upper(shot, strip_punctuation=False)
    gcode = gcode.strip()
    print(gcode)
    gcode = gcode.replace(',','.')
    gcode = gcode.replace(' ','')
    letters = re.findall(r'[a-zA-Z]+', gcode)
    numbers = re.findall(r'[-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?', gcode)
    gcode = list(zip(letters, numbers))

    if len(gcode)>0:
        for code, number in gcode:
            if code == 'G' or code == 'M' or code == 'T' or code == 'S' or code == 'F' or code == 'X' or code == 'Y' or code == 'Z' or code == 'A' or code == 'B' or code == 'C':
                if [code, number] == ['G', '01'] or [code, number] == ['G', '1']:
                    shot_end.pop('G0', 'not')
                    shot_end.pop('G00', 'not')
                    shot_end.pop('G2', 'not')
                    shot_end.pop('G02', 'not')
                    shot_end.pop('G3', 'not')
                    shot_end.pop('G03', 'not')
                    shot_end[code + number] = 'FAUTO'
                elif [code, number] == ['G', '00'] or [code, number] == ['G', '0']:
                    shot_end.pop('G1', 'not')
                    shot_end.pop('G01', 'not')
                    shot_end.pop('G2', 'not')
                    shot_end.pop('G02', 'not')
                    shot_end.pop('G3', 'not')
                    shot_end.pop('G03', 'not')
                    shot_end[code + number] = 'FMAX'
                    shot_end['F'] = '6000'
                elif [code, number] == ['G', '03'] or [code, number] == ['G', '3']:
                    shot_end.pop('G0', 'not')
                    shot_end.pop('G0', 'not')
                    shot_end.pop('G1', 'not')
                    shot_end.pop('G01', 'not')
                    shot_end.pop('G2', 'not')
                    shot_end.pop('G02', 'not')
                    shot_end[code + number] = 'FAUTO'
                elif [code, number] == ['G', '90']:
                    shot_end.pop('G91', 'not')
                    shot_end[code + number] = 'abs'
                elif [code, number] == ['G', '91']:
                    shot_end.pop('G90', 'not')
                    shot_end[code + number] = 'inc'
                elif [code, number] == ['M', '3'] or [code, number] == ['M', '03']:
                    shot_end.pop('M4', 'not')
                    shot_end.pop('M04', 'not')
                    shot_end[code + number] = 'C_WISE'
                elif [code, number] == ['M', '4'] or [code, number] == ['M', '04']:
                    shot_end.pop('M3', 'not')
                    shot_end.pop('M03', 'not')
                    shot_end[code + number] = 'C_C_WISE'
                elif [code, number] == ['M', '8'] or [code, number] == ['M', '08']:
                    shot_end.pop('M9', 'not')
                    shot_end.pop('M09', 'not')
                    shot_end[code + number] = 'COOLANT'
                elif [code, number] == ['M', '9'] or [code, number] == ['M', '09']:
                    shot_end.pop('M8', 'not')
                    shot_end.pop('M08', 'not')
                    shot_end[code + number] = 'OFF_COOLANT'
                else:
                    shot_end[code] = number
    if 'G01' in shot_end or 'G00' in shot_end:
        if 'F' in  shot_end:
            coordinates['F'] = shot_end['F']
        if 'Z' in  shot_end:
            coordinates["Z"] = float(shot_end['Z'])
        if 'X' in  shot_end:
            coordinates["X"] = float(shot_end['X'])
        if 'Y' in  shot_end:
            coordinates["Y"] = float(shot_end['Y'])
        if 'A' in  shot_end:
            coordinates["A"] = float(shot_end['A'])
        if 'B' in  shot_end:
            coordinates["B"] = float(shot_end['B'])
        if 'C' in  shot_end:
            coordinates["C"] = float(shot_end['C'])

        Alfa, Beta, Gamma, Theta, travel_time = counts_angles(coordinates)
        angles = (Alfa, Beta, Gamma, Theta, travel_time)
        angle_main = list(round(a - b, 5) for a, b in zip(zero_angles, angles))
        if zero_angles[0] == angles[0] and zero_angles[1] == angles[1] and zero_angles[2] == angles[2] and zero_angles[3] == angles[3]:
            angle_main[4] = 0
        zero_angles = angles
        print(f'угол_A ={angle_main[0]}, угол_B ={angle_main[1]}, угол_G ={angle_main[2]}, угол_T ={angle_main[3]}')
        A, B, G, T = coordinaters(angle_main[0], angle_main[1], angle_main[2], angle_main[3], abs(angle_main[4]))
        print(f'шагов_А={A}, шагов_B={B}, шагов={G}, шагов_T={T}')
        print('-------------------')



