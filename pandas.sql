create table employee
(
 	employee_id SERIAL PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    hire_date DATE DEFAULT CURRENT_DATE,
    office_id INTEGER REFERENCES office(office_id)
);

create table office
(
	office_id SERIAL PRIMARY KEY,
	office_name VARCHAR(50) NOT NULL,
	office_loc VARCHAR(50) NOT NULL
);

alter table employee
add salary int default 20000

-- operator 

select first_name, last_name from employee
where hire_date between '2024-01-01' and '2026-01-01';

select first_name, email from employee
where first_name like '%r%';

-- clause

select first_name, last_name, age from employee
where age > 25;

select first_name, age, salary from employee
where salary between 15000 and 50000
order by age;

-- group by

select office_id, count(*) as employee_count from  employee
group by office_id
order by office_id;

SELECT office_name, COUNT(*) 
FROM office
GROUP BY office_name
HAVING COUNT(*) > 1;

-- agreggate()

SELECT salary, COUNT(office_id)
FROM employee
WHERE salary >= 70000
GROUP BY salary;

SELECT office_id, MIN(hire_date) AS senior_emp
FROM employee
GROUP BY office_id;


select sum(salary) as team_budget from employee
where salary > 10000;

select round(avg(age), 2) as avg_team_age from employee;


-- limit

select * from employee
limit 5

-- string()

SELECT first_name, LENGTH(first_name) AS length_first_name 
FROM employee
WHERE LENGTH(first_name) > 3;

select concat(first_name, '_' ,last_name) from employee
where age > 22;

-- array agg

select array_agg(age) from employee

-- numeric()

select least(100,85,120,250) as least_number 

select round(55.85555)

-- date()

select date_part('mon', hire_date) as month from employee
where hire_date < current_date

select  justify_days(interval '30 days')

----- joins

-- left join

select e.hire_date, count(e.first_name) as count_of_join from employee e
left join office o on e.office_id = o.office_id
group by e.hire_date
-- order by office_loc

-- right join

select e.first_name, e.last_name, o.office_name ,o.office_loc from employee e
full join office o on e.office_id = o.office_id
where first_name like '%e_'


-- inner join

SELECT 
    o.office_id,
    CONCAT(o.office_name, '_', o.office_loc) AS office_full,
    COUNT(e.employee_id) AS team_members,
    SUM(e.salary) AS employee_total_sal
FROM employee e
JOIN office o ON e.office_id = o.office_id
GROUP BY o.office_id, o.office_name, o.office_loc
HAVING SUM(e.salary) >= 100000;

-- full join

select e.salary, count(e.salary) from employee e
full join office o on e.office_id = o.office_id
group by salary 
having count(e.salary) >= 2



select * from employee

select * from office