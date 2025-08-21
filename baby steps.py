print("hello, data world")
apples = [ 3, 4, 2, 5, 6]
print(" total apples: ", sum(apples))
import pandas as pd
data = {'day': ['monday', 'tuesday', 'wednesday'],  'Apples' : [3, 4, 5]}
data = pd.DataFrame(data)
print(data)
import matplotlib.pyplot as plt
days = ['monday', 'tuesday', 'wednesday']
apples = [3, 4, 5]
plt.plot(days, apples)
plt.title( "apples eaten")
plt.xlabel("days")
plt.ylabel("number of apples")
plt.show()
