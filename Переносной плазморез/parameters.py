'''!!!Параметры руки!!!'''

#Параметры шагового двигателя
first_engine = 1.8/16 #Шаг первого шагового двигателя в градусах
second_engine = 1.8/16 #Шаг второго шагового двигателя в градусах
third_engine = 1.8/16 #Шаг третьего шагового двигателя в градусах
fourth_engine = 1.8/16 #Шаг четвертого шагового двигателя в градусах
engine_parameters = {'Alfa':first_engine, 'Beta':second_engine, 'Gamma':third_engine, 'Teta':fourth_engine}

#Передаточное число редукторов в плазморезе
first_gearbox = 30 #Передаточное число первого редуктора
second_gearbox = 30 #Передаточное число второго редуктора
third_gearbox = 30 #Передаточное число третьего редуктора
fourth_gearbox = 30 #Передаточное число четвертого редуктора
gearboxes = {'Alfa':first_gearbox, 'Beta':second_gearbox, 'Gamma':third_gearbox, 'Teta':fourth_gearbox}


#Колени плазмореза
first_knee = 150 #Размер первого колена в мм 
second_knee = 500 #Размер второго колена в мм
third_knee = 500 #Размер третьего колена в мм
fourth_knee = 150 #Размер четвертого колена в мм
knee_sizes = {"first":first_knee, "second":second_knee, "third":third_knee, "fourth":fourth_knee}


