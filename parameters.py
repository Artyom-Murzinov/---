'''!!!Параметры руки!!!'''

#Параметры шагового двигателя
first_engine = 1 #Шаг первого шагового двигателя в градусах
second_engine = 1 #Шаг второго шагового двигателя в градусах
third_engine = 1 #Шаг третьего шагового двигателя в градусах
fourth_engine = 1 #Шаг четвертого шагового двигателя в градусах
engine_parameters = {'first':first_engine, 'second':second_engine, 'third':third_engine, 'fourth':fourth_engine}

#Передаточное число редукторов в плазморезе
first_gearbox = 1/30 #Передаточное число первого редуктора
second_gearbox = 1/30 #Передаточное число второго редуктора
third_gearbox = 1/30 #Передаточное число третьего редуктора
fourth_gearbox = 1/30 #Передаточное число четвертого редуктора
gearboxes = {'first':first_gearbox, 'second':second_gearbox, 'third':third_gearbox, 'fourth':fourth_gearbox}


#Колени плазмореза
first_knee = 150 #Размер первого колена в мм 
second_knee = 500 #Размер второго колена в мм
third_knee = 500 #Размер третьего колена в мм
fourth_knee = 150 #Размер четвертого колена в мм
knee_sizes = {"first":first_knee, "second":second_knee, "third":third_knee, "fourth":fourth_knee}


