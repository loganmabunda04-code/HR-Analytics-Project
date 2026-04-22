What is this project?

This project takes messy, unformatted text from resumes and turns it into clean, structured data. I built this as part of my Postgraduate Diploma in Data Science to show how raw text can be transformed into useful HR insights.I built this entire project without using any external data libraries like Pandas or NumPy.
Instead of relying on pre-built shortcuts, I wrote custom Python code using standard lists, dictionaries, and loops to read, clean, and analyze the data. This shows my ability to write efficient, ground-level code and solve problems from scratch.

What does it actually do?

The code reads raw resume files, extracts the important details (like age, salary, and performance), and calculates two main business metrics:

Average Salary by Age Range: Figuring out what different age groups are being paid.

Average Department Performance: Grouping individual employee scores to see which departments are performing the best.

How the files are organized

uncleaned_dataset.csv — This folder holds the dummy/anonymized unstructured resume text files.

data_cleaning.py — The script that handles the messy job of extracting the right words and numbers from the raw text.

metrics.py — The script that takes the clean data and actually calculates the averages and performance scores.

Project_Report.pdf — My full, detailed write-up on how I approached the problem and developed the solution.
