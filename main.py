import seaborn as sns
import matplotlib.pyplot as plt

df = sns.load_dataset('tips')
df = df.dropna()
print(df.head())
print(df.info())

sns.barplot(x = 'day',y = 'total_bill',hue = 'sex', data = df)
plt.title("Average Total bill per day by gender")
plt.xlabel("Day")
plt.ylabel("Average bill")
plt.show()

sns.countplot(x = 'day',hue = 'sex', data = df)
plt.title("No. of diners per day per day by gender")
plt.xlabel("Day")
plt.ylabel("Count")
plt.show()

sns.boxplot(x = 'day',y = 'total_bill', data = df)
plt.title("Spread of total bill per day")
plt.xlabel("Day")
plt.ylabel("Total bill($)")
plt.show()

sns.stripplot(x = 'day',y = 'total_bill', data = df,jitter = True)
plt.title("Every Bill amount per day")
plt.xlabel("Day")
plt.ylabel("Total bill($)")
plt.show()

sns.swarmplot(x = 'day',y = 'total_bill', data = df)
plt.title("Every Bill amount per day")
plt.xlabel("Day")
plt.ylabel("Total bill($)")
plt.show()

sns.jointplot(x='total_bill', y='tip', data=df)
plt.suptitle("Total bill vs tip",y = 1.02)
plt.show()

sns.jointplot(x='total_bill', y='tip', data=df,kind='kde')
plt.suptitle("Total bill vs tip",y = 1.02)
plt.show()

sns.pairplot(df[['total_bill','tip','size']])
plt.suptitle("Total bill,tip and size -- pairplot",y = 1.02)
plt.show()

sns.pointplot(x = 'day',y = 'total_bill',hue = 'sex', data = df)
plt.title("Average Total bill per day by gender")
plt.xlabel("Day")
plt.ylabel("Average bill")
plt.show()

sns.lmplot(x='total_bill', y='tip', data=df)
plt.suptitle("Total bill vs tip",y = 1.02)
plt.show()
