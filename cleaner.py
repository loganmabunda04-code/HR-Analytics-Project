import math
from datetime import datetime
from helper import read_hr_data


def remove_null_salaries(data):
    no_nulls=[]
#iterate through each row of the sublist
    for row in data:
    #reach for the salary row, indexed at index 4
        salary=row[4]
    #check whether the salary entry is null or not, if salary is not null, add it to the new list
        if math.isnan(salary)== False:
            no_nulls.append(row)
#replace original list with the new list, excluding null salary entries
    return no_nulls


def standardize_departments(data):
    #iterate through the data, row 2, index 1 and set all the department names to lowercase
    for row in data:
        #only check row index 1 where department names are, select each entry to lower case
        row[1]= row[1].lower()

def remove_invalid_performance_ratings(data):    
    valid_r =  [] # Create a 2D list whereby we will store lists with valid ratings

    for r in range(len(data)): #Loop through the 2D list data to get the index 6 of each row from data which contains ratings
        if (data[r][6]  < 0):    # Check if the rating found in the indexed list from data is a negative number
            continue  # if it is negative, continue to the next index
        elif (data[r][6]  > 5):   # Check if the rating found in the indexed list from data a greater than 5
            continue # if it is greater than 5, continue to the next index 
        else:
            valid_r.append(data[r]) # add all those rows which are not filtered by the if statement into list with good
    return valid_r
def fix_format_dates(data):
    for i in range(len(data)): # use for loop to loop through the 2D list
        
        if "-" in data[i][9]: #Check if date string has the character "-" in it
            continue # if it does continue to the next iteration
        else:
            a = data[i][9].split("/") # if it does not, split the date string by "/" into a list
            data[i][9] = a[2] + "-" + a[1] + "-" + a[0] # rearrange from DD/MM/YYYY to YYYY-MM-DD

def remove_invalid_dates(data):
    Valid_data = [] # create a 2D list where we will store our valid data

    for r in range(len(data)): # Loop through the 2D list data
       x = data[r][9]         # index the column we need and assign it to variable x
       a = x.split("-")     #split x into a list which we will index

       if int(a[0]) < 2015:    #index year and check if it is not before 2015
            continue     # if not move on to the next iteration
       elif int(a[0]) > 2025: #index year and check if it is not after 2025
              continue     # if not move on to the next iteration
       elif int(a[1]) > 12:  #index month and check if it is more than twelve
              continue
       elif int(a[0]) % 100 == 0 and int(a[1]) == 2: 
                     if int(a[0]) % 400 == 0: #index year and check if it a leap year
                            if 0 < int(a[2]) < 30: 
                                  Valid_data.append(data[r]) 
       elif int(a[0]) % 4 == 0 and int(a[1]) == 2:   
                     if 0 < int(a[2]) < 30: 
                           Valid_data.append(data[r])                          
       elif int(a[1]) == 2: #index month and check if it February 
              # FIXED: Added < 1 to catch day '00'
              if int(a[2]) > 28 or int(a[2]) < 1: 
                     continue       # if not move on to the next iteration
              else:
                     Valid_data.append(data[r])
       elif int(a[2]) < 1: # index the day and check if it is not less than 01 
            continue  # if not move on to the next iteration
       elif int(a[2]) > 30: # index the day and check if it is more than 30
            continue # if not move on to the next iteration
       else:
           Valid_data.append(data[r])  # if all the conditions are tested what is left is valid date then you just add it to the valid data list
       
    return Valid_data
    
if __name__ == "__main__":
    # Load uncleaned data from CSV file
    data = read_hr_data('uncleaned_dataset.csv')
    print(f"Loaded {len(data)} employee records\n")
    
    print("=" * 70)
    print("DATA CLEANING")
    print("=" * 70)
    
    # Test data cleaning functions
    # Uncomment the lines below to test each cleaning function
    # You can modify the function arguments to test different inputs
    
    # 1. Remove null salaries
    removed_salaries = remove_null_salaries(data)
    print(f"Removed {len(data) - len(removed_salaries)} records with null salaries")
    x = len(data) - len(removed_salaries)
    print(f"Remaining records: {len(data) -x}\n")
    
    # 2. Standardize departments
    standardize_departments(data)
    print("Standardized department names to lowercase\n")
    
    # 3. Remove invalid performance ratings
    removed_ratings = remove_invalid_performance_ratings(data)
    print(f"Removed {len(removed_ratings)} records with invalid performance ratings")
    print(f"Remaining records: {len(data)}\n")
    
    # 4. Fix hire date formatting
    fix_format_dates(data)
    print("Fixed hire date formatting\n")
    
    # 5. Remove invalid dates
    removed_dates = remove_invalid_dates(data)
    print(f"Removed {len(removed_dates)} records with invalid dates")
    print(f"Remaining records: {len(data)}\n")
