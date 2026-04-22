import math
from datetime import datetime
from helper import read_hr_data


def get_unique_departments(data):
    departments = set()
    # Created a set to get unique names
    for row in data:
        # Iterated through the rows in the position 1 to get names
        departments.add(row[1])
    return departments


def get_gender_distribution(data):
    dept_gender_counts = {}

    # Isolate the data we need
    for row in data:
        # Iterating through row 1 to get Department names
        dept = row[1]
        # Iterating through row 2 to get genders
        gender = row[2]
        # Checking if department exists already in the dictionary
        if dept not in dept_gender_counts:
            # If no, create an empty dictionary
            dept_gender_counts[dept] = {}
            # If yes, do nothing
        # Checking if the gender exists already in the dictionary
        if gender not in dept_gender_counts[dept]:
            # if no, start the count from zero
            dept_gender_counts[dept][gender] = 0
            # if yes, do nothing
        # Increase the count of the gender for that department
        dept_gender_counts[dept][gender] += 1

    # Convert to percentages
    result = {}
    # Loop through the dictionary
    for dept, genders in dept_gender_counts.items():
        # Calculate the total number of people in that department
        total = sum(genders.values())
        # Create a new dictionary entry for that department
        result[dept] = {}
        # Now loop through each gender in that department
        for gender, count in genders.items():
            # Convert to a percentage
            result[dept][gender] = round((count / total) * 100, 2)
    
    return result
            


def get_avg_age_by_department(data):
    dept_ages = {}
    # Isolate the data we need
    for row in data:
        dept = row[1]
        age = row[3]
        # Check if the department exists       
        if dept not in dept_ages:
            # If no, create a list as the value for the department within the dictionary
            dept_ages[dept] = []
        # Add the age to department list      
        dept_ages[dept].append(age)

    # Calculate averages
    result = {}
    # Loop through previously created dictionary's items
    for dept, ages in dept_ages.items():
        # Average calculation
        avg = sum(ages) / len(ages)
        # Store the result
        result[dept] = round(avg, 2)
        
    return result
    


def get_retention_rate(data):
    # initialise count for active and total employees
    active_employees = 0
    total_employees = 0

    # get the employee status from the data
    for row in data:
        status = row[8]

        # based on the status, check for all active employees 
        # and add them to active and total count
        if status == "Active":
            active_employees += 1
            total_employees += 1
        # add all resigned employees to total count
        elif status == "Resigned":
            total_employees += 1
        
    # calculate the retention rate
    retention_rate = float((active_employees / total_employees) * 100)
    # round off retention rate to 2 decimal places
    retention_rate = round(retention_rate,2)

    return retention_rate

def get_turnover_rate_by_department(data):
    # create dictionaries for the dept total and resigned total
    dept_total = {}
    dept_resigned = {}

    # initialise the counts
    total = 0
    resigned_total = 0

    # get the employee status and department from the data
    for row in data:
        status = row[8]
        dept = row[1]

        # initialise the departments if they have not been seen before
        if dept not in dept_total:
            dept_total[dept] = 1
            dept_resigned[dept] = 0

        # else add to the dept total count if seen before    
        else:
            dept_total[dept] += 1

        # add resigned employees to resigned dict
        if status == "Resigned":
            dept_resigned[dept] += 1
    
    # create dictionary for the turnover rate
    turnover_rate = {}

    # iterate through the total dictionary
    for dept in dept_total:
        total += dept_total[dept]
        resigned_total = dept_resigned[dept]
        
        # in the case that turnover does not fall within range
        if total == 0:
            turnover_rate[dept] = 0.0
        else:
            # calculate turnover rate
            rate = (resigned_total/total) * 100
            # add rounded turnover rate to dept
            turnover_rate[dept] = round(rate,2)

    return turnover_rate

def get_avg_salary_by_age_range(data, min_age, max_age):
    total_salary = 0
    employee_count = 0

    #Loop through each employee record in the list
    for employee in data:
        age = employee[3]
        salary = employee[4]
        #Check if the employee's age falls withing the age range
        if min_age <= age <= max_age:
            total_salary += salary
            employee_count += 1
    #For the cases where no employees fall within the range
    if employee_count == 0:
        average_salary = 0.0
    else:
        #Calculate the average
        average_salary = total_salary/employee_count

    #Return the average rounded to 2 decimal places
    return round(average_salary,2)

def get_avg_dept_performance_by_training_range(data, min_hours, max_hours):
    #Fill the dictionary with all 5 company departments
    departments = ['engineering', 'sales', 'hr', 'marketing', 'product']
    dept_totals = {dept: 0.0 for dept in departments}
    dept_counts = {dept: 0 for dept in departments}

    #Accumulate performance ratings
    for employee in data:
        dept = employee[1]
        training_hours = employee[5]
        performance = employee[6]

        if min_hours <= training_hours <= max_hours:
            if dept in dept_totals:
                dept_totals[dept] += performance
                dept_counts[dept] += 1

    averages = {}
    for dept in dept_totals:
        #For cases where no employees fall within the range
        if dept_counts[dept] == 0:
            averages[dept] = 0.0
        else:
            #Calculate the average and round it to 2 decimal places
            avg_perf = dept_totals[dept] / dept_counts[dept]
            averages[dept] = round(avg_perf, 2)

    return averages 

if __name__ == "__main__":
    # Load cleaned data from CSV file
    data = read_hr_data('cleaned_dataset.csv')
    print(f"Loaded {len(data)} employee records\n")
    
    print("=" * 70)
    print("METRICS CALCULATION")
    print("=" * 70)
    
    # Test metrics functions
    # Uncomment the lines below to test each metrics function
    # You can modify the function arguments to test different inputs
    
    # 1. Get unique departments
    depts = get_unique_departments(data)
    print(f"\nUnique departments: {depts}")
    
    # 2. Get gender distribution per department
    gender_dist = get_gender_distribution(data)
    print(f"\nGender distribution by department:")
    for dept, dist in gender_dist.items():
        print(f"  {dept}: {dist}")
    
    # 3. Get average age per department
    avg_age = get_avg_age_by_department(data)
    print(f"\nAverage age by department:")
    for dept, age in avg_age.items():
        print(f"  {dept}: {age}")
    
    # 4. Get retention rate
    retention = get_retention_rate(data)
    print(f"\nOverall retention rate: {retention}%")
    
    # 5. Get turnover rate per department
    turnover = get_turnover_rate_by_department(data)
    print(f"\nTurnover rate by department:")
    for dept, rate in turnover.items():
        print(f"  {dept}: {rate}%")
    
    #6. Get average salary for age range
    avg_sal_age = get_avg_salary_by_age_range(data, 25, 35)
    print(f"\nAverage salary for employees aged 25-35: ${avg_sal_age}")
    
    # 7. Get average department performance by training hours range
    avg_perf_training = get_avg_dept_performance_by_training_range(data, 20, 40)
    print(f"\nAverage performance rating by department for employees with 20-40 training hours:")
    for dept, rating in avg_perf_training.items():
        print(f"  {dept}: {rating}")
