''' Toulouse Business School MSc AIBA

Course: Python for Data Science -- PROJECT
Author: YOUR NAME HERE
Version: v1.0
'''

"""
PROJECT INSTRUCTIONS
---
Your project shoud :
- import the following packages:
    - matplotlib
    - pandas
- load the dataset into a pandas DataFrame
- have at least one variable defined and printed
- print a filtered dataframe with a comparison operator
- print a filtered dataframe with a boolean operator
- have a for-loop to create a new column to the DataFrame
- display a plot:
    - either a line-plot, a scatter-plot, or a histogram-plot
    - with x-axis and y-axis labels
    - with a title
- have some comments
"""
def main():
    print("Starting the project...")
# import pandas and matplot
import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset of salaries 
df = pd.read_csv('./Data_Science_Fields_Salary_Categorization.csv', index_col=0)
print(df)
print(df["Experience"])

# Clean salary 
df['Salary_In_Rupees'] = df['Salary_In_Rupees'].str.replace(',', '').astype(float)

# Histograme of salary in Rupees
plt.hist(df['Salary_In_Rupees'])
plt.xlabel('Salary in Rupees')
plt.ylabel('Frequency')
plt.title('Salary Distribution')
plt.show()

# Convert it in Euros
df['Salary_In_Euros'] = df['Salary_In_Rupees'] * 0.0097
print(df['Salary_In_Euros'])

# Histograme of salary in Euro
plt.hist(df['Salary_In_Euros'])
plt.xlabel('Salary_In_Euros')
plt.ylabel('Frequency')
plt.title('Salary Distribution')
plt.show()

#Dataframe 
high_salary = df[df['Salary_In_Rupees'] > 10000000]
print(high_salary)

salary_senior = df[(df['Experience'] == 'SE')]
print(salary_senior)

#Loop for classifie salary and add colomn
salary_levels = []
for salary in df['Salary_In_Rupees']:
    if salary < 500000:
        salary_levels.append('Low')
    elif salary < 1000000:
        salary_levels.append('Medium')
    else:
        salary_levels.append('High')

df['Salary_Level'] = salary_levels
print(df[['Salary_In_Rupees', 'Salary_Level']])


avg_salary_by_exp = df.groupby('Experience')['Salary_In_Rupees'].mean()
print("\nAverage salary by experience:")
print(avg_salary_by_exp)
plt.bar(avg_salary_by_exp.index, avg_salary_by_exp.values, color='skyblue', edgecolor='black')
plt.xlabel('Experience Level')
plt.ylabel('Average Salary (in Rupees)')
plt.title('Average Salary by Experience Level')
plt.show()
    print("... project ended.")

if __name__ == '__main__':
    main()