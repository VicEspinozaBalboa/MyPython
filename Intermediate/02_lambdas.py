# Lambdas
sum_two_values = lambda first_value, second_value: first_value + second_value
print(sum_two_values(2 , 4))

def sum_tree_values(value):
    return lambda first_value, second_value: first_value + second_value + value
print (sum_tree_values(5)(2,4))