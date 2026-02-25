import pandas as pd
from sqlalchemy import create_engine
from credential import SQLALCHEMY_DATABASE_URL

engine = create_engine(SQLALCHEMY_DATABASE_URL)


emp = pd.read_sql_table('employee', con = engine)
office = pd.read_sql_table('office', con = engine)
print(emp)


#  Hire_date between '2024-01-01' and '2026-01-01'
hire_date_between = emp.loc[emp['hire_date'].between('2024-01-01', '2026-01-01'), ['first_name', 'last_name'] ]
print(hire_date_between)

#  first_name like '%r%'
like_operator = emp.loc[emp['first_name'].str.contains('r'), ['first_name', 'email']]
print(like_operator)

#   where age > 25
age = emp.loc[(emp['age'] > 25), ['first_name', 'last_name', 'age']]
print(age)

#   where salary between 15000 and 50000 order by age
clause_2 = emp.loc[emp['salary'].between(15000, 50000), ['first_name', 'age', 'salary']].sort_values(by='age', ascending=True)
print(clause_2)

#   group by office_id order by office_id
group_office_id = emp.groupby('office_id')['office_id'].count().sort_values(ascending=True)
print(group_office_id)

#   group by office_id, office_name having count(*) = 1
office_count = office.groupby('office_name').size().reset_index(name='count').query('count > 1')
print(office_count)

# agreggate() count with where salary >= 70000 group by salary
employee_salary = emp[emp['salary'] >= 70000].groupby('salary')['salary'].count().reset_index(name='count')
print(employee_salary)

# agreggate() min with group by office_id (senior_emp)
senior_emp = emp.groupby('office_id')['hire_date'].min().reset_index(name='senior_emp').sort_values(by= 'senior_emp',ascending=True)
print(senior_emp)

# agreggate() sum with where salary > 10000 (team_salary)
team_salary = emp.loc[emp['salary'] > 10000, ['salary']].sum()
print(team_salary)

# agreggate() sum with avg_team_age
average_age = round(emp['age'].mean(), 2)
print(average_age)

# limit
limit = emp.head(5)
print(limit)

# first_name with its length
name_with_length = emp.loc[emp['first_name'].str.len() > 3,['first_name']].assign(length_first_name=lambda x: x['first_name'].str.len())
print(name_with_length)

# concat first_name and last_name where age > 22
concat = emp.loc[emp['age'] > 22].assign(full_name=lambda x: x['first_name'] + '_' + x['last_name'])[['full_name']]
print(concat)

# array agg
array_agg = emp['age'].tolist()
print(array_agg)

#  least(100,85,120,250)
least_df = pd.DataFrame({'num':[100,85,120,250]})
print(least_df['num'].min())

#  round(55.85555)
round_df = pd.DataFrame({'num': [55.85555]})
print(round_df['num'].round())

# change month in string format 11 to December
date = emp['hire_date'].where(emp['hire_date'] < '2024-02-05').dt.month_name().dropna( )
print(date)

# interval
interval = pd.Timedelta('30 days').days
print(interval)

# left join
left_join = pd.merge(emp, office, on= 'office_id', how='left').groupby('hire_date')['hire_date'].count().sort_values()
print(left_join)

# right join
right_join = pd.merge(emp, office, on= 'office_id', how='right', indicator=True)
filter_right_join = right_join.where(emp['first_name'].str.contains(r'.*e.$', na=False))[['first_name','last_name','office_name', 'office_loc']]
print(filter_right_join.dropna())

# inner join
inner_join = pd.merge(emp, office, on='office_id', how='inner')
inner_join_groupby = inner_join.groupby(['office_id', 'office_name', 'office_loc']).agg(team_members= ('employee_id', 'count'), employee_salary = ('salary', 'sum'))
inner_having = inner_join_groupby.query('employee_salary >= 100000')
print(inner_having)

# full join
full_join = pd.merge(emp, office, on= 'office_id', how='outer')
full_join_groupby = full_join.groupby('salary')['salary'].count().reset_index(name ='salary_count')
full_havging = full_join_groupby.query('salary_count >= 2')
print(full_havging)