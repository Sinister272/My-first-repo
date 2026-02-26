import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import numpy as np
import pandas

excel = pandas.read_excel('New Payout.xlsx')
r1 = float(excel.iloc[0,1])  # type:ignore

x = 1
y = np.linspace(0,r1,20)

plt.style.use("seaborn-v0_8")


fig, axis = plt.subplots()
print(plt.style.available)

axis.grid(color= "#15BCD2", alpha= 0.6)
axis.set_facecolor('#2f2f2f')
fig.set_facecolor('black')
fig.set_size_inches(5,5)
animated_line, = axis.plot([],[], marker = 'o', markersize = 10, markerfacecolor= 'red')


plt.xlim(0,10)
plt.ylim(0,10)
plt.xticks(range(0,10,1), color = 'blue')
plt.yticks([r1], color= 'blue')

def update_line(frame):
    animated_line.set_data(np.ones(1),y[:frame])
    
    return animated_line,

animation = FuncAnimation(fig=fig,
                          func=update_line,
                          interval=25,
                          frames=30,
                          repeat=False)

plt.show()