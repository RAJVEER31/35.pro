import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

tips = pd.read_csv('Tips Dataset.csv')

print(tips['size'].describe())
print(tips['tip'].describe())
print(tips['total_bill'].describe())

sns.histplot(tips['total_bill'], kde=True)
plt.title('Histogram of Total Bill with KDE')
plt.xlabel('Total Bill')
plt.ylabel('Frequency')
plt.show()

sns.scatterplot(data=tips, x='total_bill', y='tip', hue='time')
plt.title('Scatter Plot of Total Bill vs Tip with Time as Hue')
plt.xlabel('Total Bill')
plt.ylabel('Tip')
plt.show()  

sns.pairplot(tips, hue='gender')
plt.suptitle('Pair Plot with Gender as Hue')
plt.show()
sns.boxplot(x='day', y='total_bill', data=tips)
plt.title('Box Plot of Total Bill by Day')
plt.xlabel('Day of the Week')
plt.ylabel('Total Bill')
plt.show()
sns.violinplot(x='day', y='tip', data=tips)
plt.title('Violin Plot of Tip by Day')
plt.xlabel('Day of the Week')
plt.ylabel('Tip')
plt.show()
sns.barplot(x='day', y='total_bill', data=tips)
plt.title('Bar Plot of Average Total Bill by Day')
plt.xlabel('Day of the Week')
plt.ylabel('Average Total Bill')
plt.show()