# PROJECT 1 OF PANDAS 
# EMPLOYEE DATA ANALYSES ***

import pandas as pd
df = pd.read_csv('employee_data.csv') # reading employees  data

# displaying first 5 and last 5 rows of data
print('\nFirst five rows of data')
print(df.head(5))
print('\nLast five rows of data')
print(df.tail(5))

# DISPLAYING BASIC INFORMATION OF THE DATAFRAME
print('\nBasic information of the data frame')
df.info()


# DISPLAYING STATISTICAL SUMMARY OF THE DATA
print('\nStatistical summary of the data is')
print(df.describe())


# FINDING TOTAL NUMBER OF EMPLOYEES
print('\nTotal number of employees are')
print(len(df))


# FINDING AVERAGE SALARY OF ALL THE EMPLOYEES
print('\nAverage salary of all the employees')
print(df['Salary'].mean())


# HIGHEST AND LOWEST SALARY AMONGS EMPLOYEES
print('\nThe maximum salary is')
print(df['Salary'].max())
print('\nThe minimum salary is')
print(df['Salary'].min())



# Filter and display only the employees who belong to the IT department.
print("\nEmployees belong to IT department are")
it_depar = df[df['Department'] == 'IT']
print(it_depar)


# Display only those employees whose Salary is greater than 60000.
print("\nEmployees whose salary greater than 60000 are")
sal = df[df['Salary'] > 60000]
print(sal)


# Display the employees sorted by Salary in descending order (highest salary first).
print('\nSalary of employees in descending order')
sorted_sal = df.sort_values(by= 'Salary',ascending=False , axis=0)
print(sorted_sal)



# Adding new column called bonus 
df['Bonus'] = df['Salary'] * 0.1
print('\nDataframe with new column is')
print(df)


# average salary for each department
avg_sal = df.groupby('Department')['Salary'].mean()
print('\nAverage salary of each department')
print(avg_sal)


# emloyes with maximum experience
print('\nMaximum experience: ')
max_exp = df['Experience'].max()
emp_exp = df[df['Experience']==max_exp]
print(emp_exp)


# number of employees in each department
print('\nNumber of employees in each department')
emp_count = df.groupby('Department')['Name'].count()
print(emp_count)



# total salary paid by each dapartment
print('\nTotal salary paid by each department')
total_sal = df.groupby('Department')['Salary'].sum()
print(total_sal)



# displaying top 3 highest paid employees
print('\nHighest paid employees are')
high_emp = df.sort_values(by='Salary',ascending=False,axis=0)
print(high_emp.head(3))