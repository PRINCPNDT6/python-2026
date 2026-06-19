a = (input('Enter The Number: '));

def tables(a):
    try:
        for i in range(1, 11):
            print(f'{int(a)} X {i} = {int(a)*i}')
    except Exception as e:
        print(f'Value error is: {e}')

    


print("Some imp lines of code")
print(f'Multiplication of {a} is: ')
tables(a)
# print(f'Multiplication of {a} is: ')
# tables(3)
 
print('End of code')

#value Error 
#Index Error
