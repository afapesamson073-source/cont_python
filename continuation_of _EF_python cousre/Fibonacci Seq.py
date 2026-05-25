# fibonacci sequence  0 1 1 2 3 5 8 13 21 34
from collections import Counter

number_names = [
    '',
    'thousand',
    'million',
    'billion',
    'trillion',
    'quadrillion',
    'quintillon',
    'sextilion',
    'octillion',
    'Septillion',
    'Octillion',
    'Nonillion',
    'Decillion',

]

a = 0
b = 1

for i in range(100):

    num = f'{a:,d}'
    count_commas = num.count(',')
    large_nums = number_names[count_commas]
    print(large_nums,num)

    c = a + b

    a = b
    b = c

