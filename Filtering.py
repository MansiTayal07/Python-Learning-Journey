import numpy as np 
#Filtering = Refers to the process of selecting elements
#            from an array that match a given array.
ages= np.array([[13,23,41,19,17],
                [21,20,18,27,90]])
teenagers = ages[ages<20]
print("Teenagers: ",teenagers)
adults = ages[(ages>18)&(ages<65)]
#In python we use 'and' but in numpy we use '&'
print("Adults: ",adults)
random_people= ages[(ages<18) | (ages>65)]
print("Random People; ",random_people)
evens= ages[ages%2==0]
odds= ages[ages%2!=0]
print("Evens: ",evens)
print("Odds: ",odds)
#where function = used to keep shape intact
people= np.where(ages<=19, ages, 0)
print(people)