# Funciones de orden superior
def sum_one(value):
    return value + 1
    

def sum_two_values_and_one (first_value, second_value, f_sum_one):
    return f_sum_one(first_value + second_value)

print (sum_two_values_and_one(5 , 2, sum_one))