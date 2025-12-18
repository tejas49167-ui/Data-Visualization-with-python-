import matplotlib.pyplot as plt 

overs = [i for i in range(15)] 

runs_scored = [0,7,12,20,39,49,61,83,86,97,113,116,123,137,14] 


plt.plot(overs,runs_scored)

plt.xlabel('Overs')
plt.ylabel('Runs Scored')
plt.title('Run scoring in an T20 cricket match ')
plt.grid(True)
plt.show() 