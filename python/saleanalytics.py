import numpy as np
import matplotlib.pyplot as plt

months = ['January', 'February', 'March', 'April', 'May', 'June',
          'July', 'August', 'September', 'October', 'November', 'December']
sales = [1200,1598,4563,9878,5555,5432,6789,1234,9876,5432,8765,4321]

print("\n ************* Company Sales Analytics ****************")

total_sales = np.sum(sales)
average_sales = np.mean(sales)
print("\nTotal sales for this year : ", total_sales,"$")
print("Total average sales for this year : ",average_sales,"$")

high_sales = np.max(sales)
low_sales = np.min(sales)
print("\nHighest sales of this year : ",high_sales,"$")
print("Lowest sales of this year : ",low_sales,"$")

best_month = np.argmax(sales)
worst_month = np.argmin(sales)
print("\nBest sales of this year is : ",months[best_month])
print("Worst sales of this year is : ",months[worst_month])

months = np.array(months)
above_avg = months[sales>np.mean(sales)]
below_avg = months[sales<np.mean(sales)]
print("Above average months : ",above_avg)
print("Below average months : ",below_avg)

plt.pie(sales, labels=months, autopct='0.1f%%')
plt.title("Sales Distribution by Month")
plt.show()

print("\n-------------- Thank You ! ---------------")


