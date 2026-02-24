import pandas as pd
from sqlalchemy import create_engine
from credential import SQLALCHEMY_DATABASE_URL

engine = create_engine(SQLALCHEMY_DATABASE_URL)


emp = pd.read_sql_table('employee', con = engine)
office = pd.read_sql_table('office', con = engine)
# print(emp)

emp = employee.to_string()

# Hire_date between '2024-01-01' and '2026-01-01'
operator_1 = emp.loc[emp['hire_date'].between('2024-01-01', '2026-01-01'), ['first_name', 'last_name'] ]
print(operator_1)

# first_name like '%r%'
operator_2 = emp.loc[emp['first_name'].str.contains('r'), ['first_name', 'email']]
print(operator_2)

# where age > 25
clause_1 = emp.loc[(emp['age'] > 25), ['first_name', 'last_name', 'age']]
print(clause_1)

# where salary between 15000 and 50000 order by age
clause_2 = emp.loc[emp['salary'].between(15000, 50000), ['first_name', 'age', 'salary']].sort_values(by='age', ascending=True)
print(clause_2)


# group by office_id order by office_id
group_by1 = emp.groupby('office_id')['office_id'].size().sort_values(ascending=False)
print(group_by1)

# group by office_id, office_name having count(*) = 1
office_column = office[office['office_id'], office['office_name']]
print(office_column)
group_by2 = office.groupby('office_name').filter(lambda x: x['office_id'].count() > 1)
print(group_by2)


office_count = office.groupby('office_name').size().reset_index(name='count').query('count > 1')
print(office_count)

employee_salary = emp.loc[emp['salary'] >= 70000].groupby('salary')['office_id'].count().reset_index(name='count')
print(employee_salary)

senior_emp = emp.groupby('office_id')['hire_date'].min().reset_index(name='senior_emp')
print(senior_emp)

team_salary = emp.loc[emp['salary'] > 10000, ['salary']].sum()
print(team_salary)

round_off = round(emp['age'].mean(), 2)
print(round_off)

limit = emp.head(5)
print(limit)

len_name = emp.loc[emp['first_name'].str.len() > 3,['first_name']].assign(length_first_name=lambda x: x['first_name'].str.len())
print(len_name)

concat = emp.loc[emp['age'] > 22].assign(full_name=lambda x: x['first_name'] + '_' + x['last_name'])[['full_name']]
print(concat)

array_agg = emp['age'].tolist()
print(array_agg)