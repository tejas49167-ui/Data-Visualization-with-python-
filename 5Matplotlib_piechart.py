import matplotlib .pyplot as plt 

X = [34,89,72,78]

plt.figure(figsize = (10,10))
plt.pie(X,autopct='%lf%%',radius=1.2 , labels = ['Sat','Sun' , 'Thur' , 'Fri'])

plt.show() 