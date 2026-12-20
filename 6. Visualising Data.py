import matplotlib.pyplot as plt

#Line Graph
days = [1, 2, 3, 4, 5, 6, 7]
temperature = [20, 21, 22, 25, 27, 12, 30]

plt.plot(days, 
         temperature, 
         color = 'red', 
         linewidth = 4, 
         linestyle = '-.', 
         marker = '*', 
         markersize = 12, 
         markerfacecolor = 'blue', 
         label = 'Temperature')

plt.xlabel('Days of the Week')
plt.ylabel('Temperature (C)')
plt.title('Temperature in Week 1')
plt.grid(True, linestyle = ':')

plt.show()

# Pie Chart
activities = ['Sleep', 'Sport', 'Study', 'Eating', 'Relax']
duration = [8, 2, 4, 1, 9]
colours = ['blue', 'green', 'red', 'orange', 'gray']
explode = [0, 0.1, 0, 0.2, 0]

plt.pie(duration,
        labels = activities,
        colors = colours,
        explode = explode,
        autopct = '%1.1f%%')

plt.title('Activities Completed in a day')
plt.legend(activities, loc = 'lower left')
plt.show()

#Bar Chart
subject = ['Mathematics', 'English', 'Biology', 'Chemistry', 'Physics']
marks = [90, 70, 88, 100, 83]

plt.bar(subject,
        marks)
plt.xlabel('Subject')
plt.ylabel('Marks Achieved')
plt.title('Marks Achieved in Every Subject')

plt.show()
