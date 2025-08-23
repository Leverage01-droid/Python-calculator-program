#user inputs the conversion side whether celcius or fahrenheit
temp_unit = input ('Convert from (C)elcius to (F)ahreinheit or (F)ahreinheit to (C)elcius?' )

#user inputs the number in decimals or whole 
value = float (input('Enter temperature value:' ))

#conversion is done using the formula
if temp_unit.lower() == 'c to f':
 answer = (value - 32) * 5/9
 print('Temperature in Fahrenheit is:', answer)

else:
    answer = (value * 9/5) + 32
    print('Temperature in Celcius is:', answer)