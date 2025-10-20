import matplotlib.pyplot as plt

months = ['Jan','Feb','mar','Apr','MAy','Jun']

sales = [150,200,250,300,280,350]

plt.plot(months,sales,marker='o',linewidth=2)

plt.title('Monthaly Sales Report')

plt.xlabel('months')

plt.ylabel('sales(in Units)')

plt.grid()

plt.show()