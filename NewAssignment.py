import pandas as pd
import matplotlib.pyplot as plt

# Task 1
# 1 & 2. 
#Path: "C:\Users\Boitumelo Dorothy\Desktop\mcProjects\week7\week7Python\adult\adult.test"
data_path = 'C:/Users/Boitumelo Dorothy/Desktop/mcProjects/week7/week7Python/adult/adult.data'
cols = ['age', 'workclass', 'workID','education','education-num','marital-status','occupation','relationship','race','gender','capital-gain','capital-loss','hour-per-week','ative-country','compensation']
df = pd.read_csv(data_path, names = cols)

# 3 & 4.
print(df.head())

# 5. Clean the dataset
#removing the rows/cols with missing values
df.dropna()#rows
df.dropna(axis=1)#cols 
#remove duplicate
df.drop_duplicates(inplace=True)
#remove columns:
df = df.drop(['gender','capital-gain','capital-loss','hour-per-week','ative-country','compensation'], axis=1)
#df = df.drop(df.columns[-1], axis=1)
#removing rows with ? characters
df = df[~df['workclass'].str.contains('\?')]
newdf = df.to_csv('C:/Users/Boitumelo Dorothy/Desktop/mcProjects/week7/week7Python/new_clean_data.txt', sep='\t')
print("***** End of task 1 *****")

# Task 2. 
# 1. Basic statistics on columns: age, workID, and education-num
age_describe = df['age'].describe()
print('Basic statistics on Age column\n',age_describe)
workID_describe = df['workID'].describe()
print('Basic statistics on workID column\n',workID_describe)
education_describe = df['education-num'].describe()
print('Basic statistics on education number column\n',education_describe)
# 2. Mean for each group
print('Mean for the age column: ',df['age'].mean())
print('Mean for the workID column: ',df['workID'].mean())
print('Mean for the education number column: ',df['education-num'].mean())
# 3.
print('Most adults on this dataset are especially on the age group are employed with little education.')
print("***** End of task 2 *****")

#Task 3. Data visualization
# Line plot
plt.plot(df['age'], df['education-num'])
plt.title('Line chart representing age vs. Education number.')
plt.xlabel('Age')
plt.ylabel('Education_number')
plt.show()
print('done with the line chart')
# Bar chart
plt.bar(df['education-num'], df['education'], color='red')
plt.title('Education information')
plt.xlabel('education-num')
plt.ylabel('education')
plt.show()
print('done with the bar chart')
# Histogram
plt.hist(df['age'], bins=5, color='red')
plt.title('Age for the adult dataset')
plt.xlabel('age')
plt.ylabel('frequency')
plt.show()
print('done with the histogram')
# Scatter plot
plt.scatter(df['age'], df['education-num'])
plt.title('Scatter plot for age and education number')
plt.xlabel('age')
plt.ylabel('education-number')
plt.show()
print('done with scatter plot')
print("***** End of task 3 *****")