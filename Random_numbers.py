import numpy as np 
rng = np.random.default_rng(seed = 1) #it would run even without 'seed' to give random numbers each time but if we use it the same output would come.
print(rng.integers(1, 100,( 3,4))) #The second number is exclusive i.e. doesnot get printed.
print(rng.integers(low = 1 , high = 7 , size=(3,2))) #The low and high is only for readability and not the syntax.

#The below code would give random floating(decimals) numbers.
np.random.seed(seed=1)
print(np.random.uniform(low=-2, high=1, size=(2,3)))
#Again the seed and low and high and size are optional and works the same way as explained above.

array=np.array([1,2,3,4,5,6,7])
rng.shuffle(array)
print(array)

fruits= np.array(["🍎","🍈","🍉","🥝"])
fruits= rng.choice(fruits, size = (4,4))
print(fruits)